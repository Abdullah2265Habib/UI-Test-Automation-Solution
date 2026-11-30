"""Framework-wide fixtures and hooks.

- Starts the NovaStore app (node server.js) if nothing answers at BASE_URL.
- Gives every scenario a fresh browser context (pytest-playwright), so
  localStorage (auth + cart) never leaks between tests.
- Shares one TestDataManager per session (Excel, SQLite, Redis).
- Allure: screenshot + page URL on failure, a final screenshot per scenario,
  the scenario's log lines and the browser console as attachments, and an
  environment.properties file describing the run.
"""
from __future__ import annotations

import logging
import platform
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import allure
import pytest

from config import settings
from data_sources.manager import TestDataManager

log = logging.getLogger("novastore")


# ---------------------------------------------------------------- app server
def _app_is_up() -> bool:
    try:
        with urllib.request.urlopen(settings.BASE_URL, timeout=2) as response:
            return response.status == 200
    except OSError:
        return False


@pytest.fixture(scope="session", autouse=True)
def app_server():
    """Make sure the app under test is reachable; start it when allowed."""
    if _app_is_up():
        yield settings.BASE_URL
        return
    if not settings.AUTO_START_SERVER:
        pytest.exit(f"NovaStore is not running at {settings.BASE_URL}", returncode=3)
    node = shutil.which("node")
    if not node:
        pytest.exit("Node.js is required to start NovaStore (server.js)", returncode=3)
    log.info("Starting NovaStore with node server.js")
    process = subprocess.Popen([node, "server.js"], cwd=settings.PROJECT_ROOT,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(50):
        if _app_is_up():
            break
        time.sleep(0.2)
    else:
        process.terminate()
        pytest.exit("NovaStore did not start within 10 seconds", returncode=3)
    yield settings.BASE_URL
    process.terminate()


# ---------------------------------------------------------------- browser
@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Context options for every test (pytest-playwright hook fixture)."""
    return {**browser_context_args, "base_url": settings.BASE_URL,
            "viewport": {"width": 1366, "height": 900}}


@pytest.fixture
def page(page, request):
    """pytest-playwright's page plus timeouts and console capture."""
    page.set_default_timeout(settings.DEFAULT_TIMEOUT_MS)
    page.set_default_navigation_timeout(settings.NAVIGATION_TIMEOUT_MS)
    console: list[str] = []
    page.on("console", lambda msg: console.append(f"[{msg.type}] {msg.text}"))
    page.on("pageerror", lambda err: console.append(f"[pageerror] {err}"))
    request.node.stash_console = console
    request.node.stash_page = page
    yield page


@pytest.fixture(autouse=True)
def _scenario_browser(page):
    """Every scenario is a UI scenario. Requesting `page` here (autouse) puts it in
    each test's fixture closure at collection time, so pytest-playwright can
    parametrize the scenarios by --browser. pytest-bdd alone only requests
    fixtures while steps run, which is too late for parametrization."""
    yield


# ---------------------------------------------------------------- test data
@pytest.fixture(scope="session")
def data_manager():
    manager = TestDataManager(default_source="excel")
    yield manager
    manager.close()


@pytest.fixture
def ctx():
    """Scenario-scoped scratchpad for values shared between steps."""
    return {}


# ---------------------------------------------------------------- logging per scenario
class _ListHandler(logging.Handler):
    def __init__(self):
        super().__init__(level=logging.INFO)
        self.lines: list[str] = []
        self.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s", "%H:%M:%S"))

    def emit(self, record):
        self.lines.append(self.format(record))


@pytest.fixture(autouse=True)
def scenario_log(request):
    handler = _ListHandler()
    root = logging.getLogger()
    root.addHandler(handler)
    if root.level > logging.INFO or root.level == logging.NOTSET:
        root.setLevel(logging.INFO)
    yield handler
    root.removeHandler(handler)
    if handler.lines:
        allure.attach("\n".join(handler.lines), name="Scenario log",
                      attachment_type=allure.attachment_type.TEXT)


# ---------------------------------------------------------------- pytest-bdd step logging
def pytest_bdd_before_scenario(request, feature, scenario):
    """Label each Allure result with the browser it ran in (the Allure test
    result exists only once the scenario starts, so this cannot go in a fixture)."""
    browser_name = request.getfixturevalue("browser_name")
    log.info("SCENARIO %s [%s]", scenario.name, browser_name)
    try:
        allure.dynamic.label("browser", browser_name)
        allure.dynamic.tag(browser_name)
    except AttributeError:
        pass


def pytest_bdd_before_step(request, feature, scenario, step, step_func):
    log.info("STEP %s %s", step.keyword, step.name)


def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    log.error("FAILED at step '%s %s': %s", step.keyword, step.name, exception)
    page = getattr(request.node, "stash_page", None)
    if page is not None:
        try:
            allure.attach(page.screenshot(full_page=True), name=f"Failure screenshot - {step.name}",
                          attachment_type=allure.attachment_type.PNG)
            allure.attach(page.url, name="Page URL at failure", attachment_type=allure.attachment_type.URI_LIST)
        except Exception as error:  # the page may already be closed
            log.warning("Could not capture failure screenshot: %s", error)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call":
        return
    page = getattr(item, "stash_page", None)
    if page is not None and not page.is_closed():
        try:
            allure.attach(page.screenshot(), name="Final state",
                          attachment_type=allure.attachment_type.PNG)
        except Exception:
            pass
    console = getattr(item, "stash_console", None)
    if console:
        allure.attach("\n".join(console), name="Browser console",
                      attachment_type=allure.attachment_type.TEXT)


# ---------------------------------------------------------------- Allure environment
def _get_os_description() -> str:
    system = platform.system()
    if system == "Windows":
        try:
            ver = sys.getwindowsversion()
            if ver.build >= 22000:
                return f"Windows 11 (Build {ver.build})"
            return f"Windows {platform.release()} (Build {ver.build})"
        except Exception:
            return f"Windows {platform.release()}"
    return f"{system} {platform.release()}"


def pytest_sessionfinish(session, exitstatus):
    results = Path(session.config.getoption("--alluredir", default=None) or settings.REPORTS_DIR / "allure-results")
    if not results.is_absolute():
        results = Path(session.config.rootpath) / results
    if not results.exists():
        return
    browsers = session.config.getoption("browser", default=None) or ["chromium"]
    headed = session.config.getoption("headed", default=False)
    (results / "environment.properties").write_text(
        "\n".join([
            f"Application={settings.BASE_URL}",
            f"Browsers={', '.join(browsers)}",
            f"Mode={'headed' if headed else 'headless'}",
            f"Python={platform.python_version()}",
            f"Platform={_get_os_description()}",
            "Data.Excel=" + settings.EXCEL_PATH.name,
            "Data.Database=" + settings.DB_PATH.name + " (SQLite)",
            f"Data.Redis={settings.REDIS_URL} (mode {settings.REDIS_MODE})",
        ]) + "\n", encoding="utf-8")
    shutil.copyfile(Path(__file__).parent / "config" / "allure_categories.json", results / "categories.json")

    # Generate single consolidated executive PDF report
    try:
        from scripts.generate_pdf_report import build_pdf
        build_pdf()
    except Exception as exc:
        log.warning("Could not auto-generate PDF report: %s", exc)
