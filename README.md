OpenStatistics
==============

OpenStatistics is a lightweight, production-ready Python library for core statistics, A/B experiment analysis, ML evaluation, monitoring, and simple visualization. It includes an optional FastAPI service, integrations with LLM tooling and the OpenAI Agents SDK, and a clean command-line interface.

Key features
------------
- Core stats: mean, variance, stddev, covariance, correlation, t-tests, proportion z-test
- Experiment tools: A/B summaries, power/sample-size, multivariate and sequential helpers
- ML evaluation: precision/recall/F1, MAE/MSE, simple benchmarking utilities
- Monitoring: rolling averages, threshold alerts, in-memory tracking
- Visualization: histograms (optional matplotlib), dashboards, binning helpers, reporting
- Integrations: `llm` CLI API, OpenAI Agents SDK wrapper, `datasette` and `sqlite-utils`
- API: optional FastAPI app exposing selected endpoints
- CLI: `openstats` entrypoint for quick computations

Install
-------

Base install:
```bash
pip install -e .
```

Optional extras:
```bash
# API server
pip install -e .[api]

# Visualization
pip install -e .[viz]

# OpenAI Agents SDK
pip install -e .[openai]

# LLM CLI integration
pip install -e .[llm]

# Datasette + sqlite-utils integration
pip install -e .[datasette]

# Developer tools
pip install -e .[dev]
```

CLI usage
---------
```bash
# Mean
openstats mean 1,2,3,4

# Two-sample t-test (Welch)
openstats ttest 1,2,3 2,3,4

# Accuracy
openstats accuracy 1,0,1,1 1,1,1,1

# LLM completion (requires llm extra and configured model)
openstats llm "Summarize OpenStatistics in one sentence."
```

FastAPI server
--------------
```bash
# Requires [api] extra
uvicorn openstatistics.ui.web_app:app --host 0.0.0.0 --port 8000

# Docker
docker build -t openstatistics-api .
docker run -p 8000:8000 openstatistics-api

# Compose (API + Datasette)
docker compose up --build
```

Examples
--------
```python
from openstatistics import mean
from openstatistics.core.experiment import ab_test_summary

print(mean([1,2,3,4]))
summary = ab_test_summary([1,2,3], [2,3,4])
print(summary)
```

Testing and coverage
--------------------
```bash
pip install -e .[dev]
pytest -q
```
The test suite enforces 100% coverage.

Development
-----------
- Code style and linting: ruff
- Type-checking (optional): mypy
- Test: pytest with pytest-cov
- CI: GitHub Actions (tests, coverage upload)

Publishing
----------
This repository is configured for standard Python packaging with `pyproject.toml`. A GitHub Actions workflow is included for running tests on pushes and pull requests. For PyPI publishing, set `PYPI_API_TOKEN` and add a publish workflow (optional).

License
-------
Apache License 2.0. See `LICENSE`.

Author
------
Nik Jois <nikjois@llamasearch.ai>