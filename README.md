# testpulse-demo

This tiny shop exists only to generate demo CI data for TestPulse. Eight cart
tests should always pass. The inventory sync test fails intentionally on 30%
of runs on average, so TestPulse can show how one test behaves over time.

## Run locally

With Python 3.11 or 3.12 in an active virtual environment, run:

```sh
python -m pip install -r requirements-dev.txt
pytest -v --junitxml=test-results/junit.xml
```

Set `FLAKY_RATE` to a probability from `0` to `1` before running pytest.
Use `0` for a clean run or `1` to reproduce `Simulated inventory sync timeout`.
Leave it unset for the default `0.3`.

## Demo CI

GitHub Actions runs the suite on pushes, pull requests, manual dispatches,
and every six hours. Each Python version uploads its own JUnit report as
`test-results-py3.11` or `test-results-py3.12`, even when a test fails.
