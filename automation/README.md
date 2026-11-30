# NovaStore UI Test Automation (Python)

Playwright + pytest-bdd (Gherkin) + Allure, with test data from Excel, SQLite and Redis.
Full write-up: see the project document "NovaStore Web UI Test Automation Framework".

## Set up (once)

```bash
cd automation
py -3 -m venv .venv                      # python3 -m venv .venv on macOS/Linux
.venv\Scripts\activate                   # source .venv/bin/activate on macOS/Linux
pip install -r requirements.txt
python -m playwright install chromium firefox webkit
python scripts/seed_test_data.py         # writes data/test_data.xlsx and data/test_data.db
npm install                              # Allure 3 report CLI (Node, no Java needed)
```

## Run

The suite starts `node server.js` itself if nothing answers at http://localhost:3000.

| Goal | Command |
| --- | --- |
| Everything, Chromium (default) | `python -m pytest` |
| All three browsers | `python -m pytest --browser chromium --browser firefox --browser webkit` |
| Watch it run | `python -m pytest --headed --slowmo 300` |
| Only smoke tests | `python -m pytest -m smoke` |
| Only data-driven tests | `python -m pytest -m datadriven` |
| One feature | `python -m pytest tests/test_cart.py` |
| One scenario | `python -m pytest -k "save10"` |
| Phone viewport | `python -m pytest --device "iPhone 13" --browser webkit` |

## Report

```bash
# 1. Single consolidated PDF report (executive summary + metrics + tables)
python scripts/generate_pdf_report.py   # writes reports/NovaStore_Test_Report.pdf
npm run report:pdf                      # shortcut

# 2. Allure 3 Interactive Web Report
npm run report        # reports/allure-results -> reports/allure-report
npm run report:open   # serve it in the browser
```

## Settings (environment variables)

| Variable | Default | Meaning |
| --- | --- | --- |
| `BASE_URL` | `http://localhost:3000` | App under test |
| `AUTO_START_SERVER` | `1` | Start `node server.js` when the app is down |
| `EXCEL_PATH` | `data/test_data.xlsx` | Excel data file |
| `DB_PATH` | `data/test_data.db` | SQLite data file |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis server |
| `REDIS_MODE` | `auto` | `auto` = real Redis if reachable else fakeredis, `real`, `fake` |
