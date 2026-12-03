# Cognifyz ML Internship — TRACEN production-readiness notes

Rules from the TRACEN Vibe Coding Trail applied to this repo. No results,
figures, notebook logic or README content were changed. New files:
`requirements.txt`, `requirements-dev.txt`, `data_utils.py`, `tests/`,
`.github/workflows/ci.yml`, `Dockerfile`, `.gitignore`. One one-word fix
was made inside the notebooks (see Fixes).

## Applied

| TRACEN rule | Where | What it does |
|---|---|---|
| 2. Caching with TTL | `data_utils.py` (`load_dataset`) | `Dataset.csv` is parsed and validated once, then cached in `data/cache/` (pickle + manifest). Cache key = source file mtime + size; TTL 7 days. Stale, changed or corrupt cache is ignored and rebuilt; a missing file or a schema change fails loudly with a clear message, never with a silent empty frame. Notebooks can adopt it with `from data_utils import load_dataset`; the existing notebook code was left untouched. |
| 6. CI/CD | `.github/workflows/ci.yml` | On push/PR to main: compile check + flake8 (E9 syntax errors, F821 undefined names), pytest unit tests, and full execution of all three task notebooks via `nbconvert --execute` (10 min timeout each, `MPLBACKEND=Agg`). A notebook that no longer runs fails the build. |
| 7. Docker | `Dockerfile`, `.dockerignore` | Pinned `python:3.13-slim`, pinned requirements, non-root user, Jupyter on port 8888. |
| 7. Reproducible env | `requirements.txt`, `requirements-dev.txt` | The repo previously had no requirements file at all (README said `pip install pandas scikit-learn matplotlib jupyter`, unpinned). Runtime deps are now pinned; dev/test deps (pytest, nbconvert, nbformat, notebook, ipykernel) are pinned separately. |
| Graceful degradation | `data_utils.py` | Cache failures never break an analysis (rebuild instead); dataset problems raise a clear error naming the file and the fix. |

## Bug fix found while applying the rules

**All three notebooks read a file that does not exist.** Every notebook
called `read_csv("Dataset .csv")` (with a space before `.csv`), but the file
in the repo is `Dataset.csv`. As committed, no notebook could run from a
fresh clone. Fixed the one word in all three notebooks
(`"Dataset .csv"` → `"Dataset.csv"`); no cell logic, outputs or results
were touched. CI now executes the notebooks, so this class of breakage is
caught automatically from now on.

## Skipped (and why)

- **Rate limiting, API gateways, load balancers, reverse proxies, circuit
  breakers, retries, idempotency, timeouts (Topics 1, 3-5, 10-14):** there
  is no API, no server and no network call in this repo. The notebooks read
  a local CSV; the only URLs in them are documentation links in markdown.
  Retries/timeouts would be dead code.
- **Kubernetes / service discovery (Topics 8-9):** no services to orchestrate.
- **Message queues / pub-sub / EDA / sagas / distributed transactions
  (Topics 15-19):** no async work, no events, no database.
- **Cron jobs (Topic 20):** no scheduled work.
- **Docker build in CI:** the image only repackages the pinned requirements,
  which CI already installs and uses to execute the notebooks; a separate
  `docker build` step would add minutes for no extra signal.

## Run the checks locally

```
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest tests/ -q
python -m py_compile data_utils.py tests/test_data_utils.py
jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=600 \
  --output-dir /tmp/executed Task_1_Restaurant_Ratings.ipynb \
  Task_3_Cuisine_Classification.ipynb Task_4_Location_Analysis.ipynb
```

## Using the cache helper in a notebook

```python
from data_utils import load_dataset
df = load_dataset()  # reads Dataset.csv, or the cache if it is valid
```
