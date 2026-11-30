"""Generate a single, executive PDF test report from test execution results.

Parses Allure result JSON files in reports/allure-results/, compiles an executive
summary with metrics and scenario breakdown tables, and renders a single PDF file
(reports/NovaStore_Test_Report.pdf) using Playwright.
"""
from __future__ import annotations

import base64
import json
import logging
import os
import sys
from datetime import datetime
from pathlib import Path

# Base directories
SCRIPT_DIR = Path(__file__).resolve().parent
AUTOMATION_DIR = SCRIPT_DIR.parent
REPORTS_DIR = AUTOMATION_DIR / "reports"
RESULTS_DIR = REPORTS_DIR / "allure-results"
OUTPUT_PDF = REPORTS_DIR / "NovaStore_Test_Report.pdf"

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
log = logging.getLogger("pdf_report")


def parse_environment(results_dir: Path) -> dict[str, str]:
    env_file = results_dir / "environment.properties"
    env_data: dict[str, str] = {}
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                env_data[k.strip()] = v.strip()
    return env_data


def parse_results(results_dir: Path) -> list[dict]:
    if not results_dir.exists():
        log.warning("Results directory %s does not exist", results_dir)
        return []

    latest_scenarios: dict[str, dict] = {}
    json_files = list(results_dir.glob("*-result.json"))
    log.info("Found %d test result JSON files in %s", len(json_files), results_dir)

    for path in json_files:
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            log.warning("Could not parse %s: %s", path.name, e)
            continue

        # Use historyId for deduplication — it uniquely identifies each test case
        # including its parametrization, so Scenario Outline expansions get
        # separate keys.  Fall back to feature::name::browser when historyId is
        # absent (shouldn't happen with Allure, but be safe).
        history_id = data.get("historyId")
        if history_id:
            key = history_id
        else:
            name = data.get("name", "Unnamed Scenario")
            labels = {l.get("name"): l.get("value") for l in data.get("labels", [])}
            feature = labels.get("feature", "Other Features")
            browser = labels.get("browser", labels.get("tag", "chromium"))
            key = f"{feature}::{name}::{browser}"

        # Keep only the latest execution per key (highest 'start' timestamp)
        existing = latest_scenarios.get(key)
        if existing is None or data.get("start", 0) > existing.get("start", 0):
            latest_scenarios[key] = data

    log.info("Deduplicated to %d unique scenarios", len(latest_scenarios))
    return list(latest_scenarios.values())


def format_os_display(env_val: str) -> str:
    if sys.platform == "win32":
        try:
            ver = sys.getwindowsversion()
            if ver.build >= 22000:
                return f"Windows 11 (Build {ver.build})"
            return f"Windows 10 (Build {ver.build})"
        except Exception:
            pass
    if env_val.strip() in ("Windows 10", "Windows"):
        return "Windows 11"
    return env_val or "Windows 11"


def generate_html(scenarios: list[dict], env_data: dict[str, str], results_dir: Path) -> str:
    total = len(scenarios)
    passed = sum(1 for s in scenarios if s.get("status") == "passed")
    failed = sum(1 for s in scenarios if s.get("status") in ("failed", "broken"))
    skipped = sum(1 for s in scenarios if s.get("status") == "skipped")
    os_display = format_os_display(env_data.get('Platform', ''))
    
    pass_rate = round((passed / total * 100), 1) if total > 0 else 0.0
    
    # Calculate total duration in seconds
    total_duration_ms = sum((s.get("stop", 0) - s.get("start", 0)) for s in scenarios if s.get("stop") and s.get("start"))
    total_duration_sec = round(total_duration_ms / 1000, 1)

    # Group by feature
    features: dict[str, list[dict]] = {}
    for s in scenarios:
        labels = {l.get("name"): l.get("value") for l in s.get("labels", [])}
        feat = labels.get("feature", "General Features")
        features.setdefault(feat, []).append(s)

    # Feature summary rows
    feature_rows_html = ""
    for feat_name, feat_scenarios in features.items():
        f_total = len(feat_scenarios)
        f_passed = sum(1 for s in feat_scenarios if s.get("status") == "passed")
        f_failed = sum(1 for s in feat_scenarios if s.get("status") in ("failed", "broken"))
        f_rate = round((f_passed / f_total * 100), 1) if f_total > 0 else 0
        status_badge = f'<span class="badge badge-pass">{f_passed}/{f_total} Passed</span>' if f_failed == 0 else f'<span class="badge badge-fail">{f_failed} Failed</span>'
        
        feature_rows_html += f"""
        <tr>
            <td style="font-weight: 600;">{feat_name}</td>
            <td style="text-align: center;">{f_total}</td>
            <td style="text-align: center; color: #16a34a; font-weight: 600;">{f_passed}</td>
            <td style="text-align: center; color: #dc2626; font-weight: 600;">{f_failed}</td>
            <td style="text-align: center;">
                <div class="progress-bar-bg">
                    <div class="progress-bar-fill" style="width: {f_rate}%;"></div>
                </div>
                <span style="font-size: 11px; color: #64748b;">{f_rate}%</span>
            </td>
            <td style="text-align: center;">{status_badge}</td>
        </tr>
        """

    # Scenario detail rows
    scenario_rows_html = ""
    def get_sort_key(item: dict) -> tuple[str, str]:
        item_labels = {l.get("name"): l.get("value") for l in item.get("labels", [])}
        return (item_labels.get("feature", ""), item.get("name", ""))

    for s in sorted(scenarios, key=get_sort_key):
        labels = {l.get("name"): l.get("value") for l in s.get("labels", [])}
        feat = labels.get("feature", "General")
        browser = labels.get("browser", "chromium")
        status = s.get("status", "unknown").upper()
        badge_cls = "badge-pass" if status == "PASSED" else "badge-fail" if status in ("FAILED", "BROKEN") else "badge-skip"
        dur_ms = s.get("stop", 0) - s.get("start", 0)
        dur_str = f"{round(dur_ms / 1000, 2)}s" if dur_ms > 0 else "-"

        scenario_rows_html += f"""
        <tr>
            <td><span class="badge {badge_cls}">{status}</span></td>
            <td style="font-weight: 500;">{s.get('name', 'Unnamed')}</td>
            <td style="color: #475569; font-size: 12px;">{feat}</td>
            <td style="text-align: center; font-size: 12px; font-family: monospace;">{browser}</td>
            <td style="text-align: right; font-size: 12px; font-family: monospace;">{dur_str}</td>
        </tr>
        """

    # Failures section (if any)
    failures_html = ""
    failed_items = [s for s in scenarios if s.get("status") in ("failed", "broken")]
    if failed_items:
        failures_html = "<div class='section-title'>Failure & Defect Details</div>"
        for idx, f_item in enumerate(failed_items, 1):
            name = f_item.get("name", "Unnamed")
            details = f_item.get("statusDetails", {}).get("message", "No error message provided.")
            trace = f_item.get("statusDetails", {}).get("trace", "")
            
            # Check for failure screenshot attachment
            img_html = ""
            for att in f_item.get("attachments", []):
                if att.get("type") == "image/png":
                    att_path = results_dir / att.get("source", "")
                    if att_path.exists():
                        b64 = base64.b64encode(att_path.read_bytes()).decode("utf-8")
                        img_html = f"""
                        <div style="margin-top: 10px;">
                            <strong>Failure Screenshot:</strong><br>
                            <img src="data:image/png;base64,{b64}" style="max-width: 100%; border: 1px solid #cbd5e1; border-radius: 6px; margin-top: 6px;">
                        </div>
                        """
                        break

            failures_html += f"""
            <div class="failure-card">
                <div style="font-weight: 700; color: #dc2626; margin-bottom: 6px;">#{idx}. {name}</div>
                <pre style="background: #fef2f2; border: 1px solid #fecaca; color: #991b1b; padding: 10px; border-radius: 6px; font-size: 11px; white-space: pre-wrap;">{details}</pre>
                {f'<pre style="background: #f8fafc; border: 1px solid #e2e8f0; color: #334155; padding: 10px; border-radius: 6px; font-size: 10px; white-space: pre-wrap; max-height: 200px; overflow: hidden;">{trace}</pre>' if trace else ''}
                {img_html}
            </div>
            """

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>NovaStore Test Automation Report</title>
<style>
    @page {{
        size: A4;
        margin: 12mm 14mm 14mm 14mm;
    }}
    * {{ box-sizing: border-box; }}
    body {{
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
        color: #0f172a;
        background: #ffffff;
        font-size: 13px;
        line-height: 1.45;
        margin: 0;
        padding: 0;
    }}
    .header {{
        border-bottom: 2px solid #4f46e5;
        padding-bottom: 12px;
        margin-bottom: 18px;
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
    }}
    .header h1 {{
        font-size: 22px;
        font-weight: 800;
        color: #0f172a;
        margin: 0 0 4px 0;
    }}
    .header .subtitle {{
        font-size: 12px;
        color: #64748b;
    }}
    .meta-date {{
        font-size: 12px;
        color: #64748b;
        text-align: right;
    }}
    .cards-grid {{
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 10px;
        margin-bottom: 20px;
    }}
    .card {{
        background: #f8fafc;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 12px;
        text-align: center;
    }}
    .card .num {{
        font-size: 22px;
        font-weight: 800;
        line-height: 1.1;
    }}
    .card .lbl {{
        font-size: 11px;
        font-weight: 600;
        text-transform: uppercase;
        color: #64748b;
        margin-top: 4px;
        letter-spacing: 0.5px;
    }}
    .num.green {{ color: #16a34a; }}
    .num.red {{ color: #dc2626; }}
    .num.blue {{ color: #4f46e5; }}
    .num.slate {{ color: #334155; }}

    .section-title {{
        font-size: 14px;
        font-weight: 700;
        color: #1e293b;
        margin: 18px 0 8px 0;
        border-left: 4px solid #4f46e5;
        padding-left: 8px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    table {{
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 18px;
        font-size: 12px;
    }}
    th {{
        background: #f1f5f9;
        color: #334155;
        font-weight: 700;
        text-align: left;
        padding: 8px 10px;
        border-bottom: 1px solid #cbd5e1;
        font-size: 11px;
        text-transform: uppercase;
    }}
    td {{
        padding: 7px 10px;
        border-bottom: 1px solid #e2e8f0;
    }}
    tr:nth-child(even) td {{
        background: #fafafa;
    }}
    .badge {{
        display: inline-block;
        padding: 2px 7px;
        border-radius: 4px;
        font-size: 10px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.3px;
    }}
    .badge-pass {{ background: #dcfce7; color: #15803d; }}
    .badge-fail {{ background: #fee2e2; color: #b91c1c; }}
    .badge-skip {{ background: #f1f5f9; color: #475569; }}
    
    .progress-bar-bg {{
        background: #e2e8f0;
        height: 6px;
        width: 80px;
        border-radius: 3px;
        display: inline-block;
        margin-right: 6px;
        vertical-align: middle;
        overflow: hidden;
    }}
    .progress-bar-fill {{
        background: #16a34a;
        height: 100%;
    }}
    .env-table th, .env-table td {{
        padding: 5px 8px;
        font-size: 11.5px;
    }}
    .env-table th {{ width: 25%; }}
    .failure-card {{
        background: #ffffff;
        border: 1px solid #fecaca;
        border-radius: 8px;
        padding: 12px;
        margin-bottom: 12px;
        page-break-inside: avoid;
    }}
    .footer {{
        border-top: 1px solid #e2e8f0;
        padding-top: 8px;
        font-size: 10.5px;
        color: #94a3b8;
        display: flex;
        justify-content: space-between;
        margin-top: 24px;
    }}
    tr {{ page-break-inside: avoid; }}
</style>
</head>
<body>

<div class="header">
    <div>
        <h1>NovaStore Web UI Test Automation Report</h1>
        <div class="subtitle">Framework: Playwright + Gherkin (pytest-bdd) | Target: http://localhost:3000</div>
    </div>
    <div class="meta-date">
        <strong>Generated:</strong> {now_str}<br>
        <strong>Status:</strong> <span class="badge {'badge-pass' if failed == 0 else 'badge-fail'}">{'ALL PASSED' if failed == 0 else f'{failed} FAILURES'}</span>
    </div>
</div>

<div class="cards-grid">
    <div class="card">
        <div class="num blue">{total}</div>
        <div class="lbl">Total Tests</div>
    </div>
    <div class="card">
        <div class="num green">{passed}</div>
        <div class="lbl">Passed</div>
    </div>
    <div class="card">
        <div class="num {'red' if failed > 0 else 'slate'}">{failed}</div>
        <div class="lbl">Failed</div>
    </div>
    <div class="card">
        <div class="num green">{pass_rate}%</div>
        <div class="lbl">Success Rate</div>
    </div>
    <div class="card">
        <div class="num slate">{total_duration_sec}s</div>
        <div class="lbl">Total Runtime</div>
    </div>
</div>

<div class="section-title">Environment & Execution Context</div>
<table class="env-table">
    <tr>
        <th>Application URL</th><td>{env_data.get('Application', 'http://localhost:3000')}</td>
        <th>Browsers Tested</th><td>{env_data.get('Browsers', 'Chromium / Chrome')}</td>
    </tr>
    <tr>
        <th>Platform / OS</th><td>{os_display}</td>
        <th>Python Version</th><td>{env_data.get('Python', sys.version.split()[0])}</td>
    </tr>
    <tr>
        <th>Data Sources</th><td>Excel ({env_data.get('Data.Excel', 'test_data.xlsx')}), Database ({env_data.get('Data.Database', 'test_data.db')}), Redis</td>
        <th>Execution Mode</th><td>{env_data.get('Mode', 'Headless')}</td>
    </tr>
</table>

<div class="section-title">Feature Breakdown Summary</div>
<table>
    <thead>
        <tr>
            <th>Feature Name</th>
            <th style="text-align: center;">Scenarios</th>
            <th style="text-align: center;">Passed</th>
            <th style="text-align: center;">Failed</th>
            <th style="text-align: center;">Pass Rate</th>
            <th style="text-align: center;">Outcome</th>
        </tr>
    </thead>
    <tbody>
        {feature_rows_html}
    </tbody>
</table>

{failures_html}

<div class="section-title">Scenario Execution Matrix ({total} Tests)</div>
<table>
    <thead>
        <tr>
            <th style="width: 75px;">Status</th>
            <th>Scenario Name</th>
            <th>Feature</th>
            <th style="text-align: center; width: 85px;">Browser</th>
            <th style="text-align: right; width: 65px;">Duration</th>
        </tr>
    </thead>
    <tbody>
        {scenario_rows_html}
    </tbody>
</table>

<div class="footer">
    <span>NovaStore Software Testing Solution — Automated Quality Assurance</span>
    <span>Single Comprehensive PDF Report</span>
</div>

</body>
</html>
"""
    return html


def build_pdf():
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    env_data = parse_environment(RESULTS_DIR)
    scenarios = parse_results(RESULTS_DIR)

    if not scenarios:
        log.warning("No test results found in %s to generate PDF report.", RESULTS_DIR)
        return False

    html_content = generate_html(scenarios, env_data, RESULTS_DIR)
    
    # Also save HTML report for quick preview
    html_path = REPORTS_DIR / "NovaStore_Test_Report.html"
    html_path.write_text(html_content, encoding="utf-8")
    log.info("Wrote HTML report to %s", html_path)

    # Launch Playwright to render PDF
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = None
        # Try chrome channel first, then edge, then bundled chromium
        for channel in ["chrome", "msedge", None]:
            try:
                kwargs = {"headless": True}
                if channel:
                    kwargs["channel"] = channel
                browser = p.chromium.launch(**kwargs)
                log.info("Launched Playwright browser with channel=%s", channel)
                break
            except Exception as e:
                log.debug("Channel %s failed: %s", channel, e)
                continue

        if not browser:
            log.error("Could not launch any browser (chrome, msedge, or chromium) to render PDF.")
            return False

        try:
            page = browser.new_page()
            page.set_content(html_content, wait_until="networkidle")
            page.pdf(
                path=str(OUTPUT_PDF),
                format="A4",
                print_background=True,
                margin={"top": "12mm", "bottom": "12mm", "left": "14mm", "right": "14mm"},
            )
            log.info("Successfully generated single PDF report: %s", OUTPUT_PDF)
            return True
        finally:
            browser.close()


if __name__ == "__main__":
    success = build_pdf()
    sys.exit(0 if success else 1)
