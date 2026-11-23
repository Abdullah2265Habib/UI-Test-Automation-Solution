## What this changes

<!-- One or two sentences. What does the reviewer need to know? -->

## Related issue

Closes #<!-- issue number -->

## Type of change

- [ ] New test case(s)
- [ ] Fix to an existing test
- [ ] Framework change (pages, data sources, config, hooks)
- [ ] Application (NovaStore UI) change
- [ ] Documentation

## How it was tested

- [ ] `python -m pytest` passes locally (Chromium)
- [ ] `python -m pytest --browser chromium --browser firefox --browser webkit` passes, if browser behaviour could differ
- [ ] New scenarios run with `-k "<name>"` and pass
- [ ] Allure report checked for new screenshots / logs

## Checklist

- [ ] Steps use page objects only (no selectors in `tests/`)
- [ ] New locators use `data-testid`
- [ ] New test data added to `data_sources/seed.py` and `python scripts/seed_test_data.py` re-run
- [ ] Gherkin reads as business language (no CSS, ids or code in feature files)
- [ ] Branch is up to date with `main`
