# CI/CD pipeline for a containerized app (GitHub Actions)

> **Sample / demo project.** A small Flask API used to show a lean, cost-aware CI/CD pipeline. It is not client code.

## Who this is for
Teams whose GitHub Actions runs are slow or expensive and want a pipeline that only runs when needed, reuses caches and fails fast.

## What the pipeline does

| Concern | How it is handled |
|---|---|
| **Fewer billed minutes** | `paths` filters: the pipeline only runs when this project (or the workflow) changes |
| **No wasted runs** | `concurrency` group cancels superseded runs on the same branch |
| **Faster installs** | pip cache keyed on the requirements file (`setup-python` cache) |
| **Faster image builds** | Docker layer cache stored in the GitHub Actions cache (`type=gha`) and dependency layer ordered before app code |
| **Quality gate** | `ruff` lint and `pytest` on a Python 3.11 / 3.12 matrix |
| **Container check** | Image is built and started, then `/health` is called as a smoke test |
| **Safe defaults** | `permissions: contents: read`, job timeouts, non-root container user, pinned dependency versions |

Workflow file: [`.github/workflows/ci-cd-pipeline.yml`](../.github/workflows/ci-cd-pipeline.yml)

## Pipeline run

A successful run: lint and tests on two Python versions, then the Docker build and container smoke test (about 50 seconds in total).

![GitHub Actions run](docs/github-actions-run.png)

## Layout
```
ci-cd-pipeline/
├── app/main.py            # Flask API (/, /health, /add/<a>/<b>)
├── tests/test_app.py
├── Dockerfile             # dependency layer first, non-root user, healthcheck
├── requirements*.txt
└── pytest.ini
```

## Run it locally
```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements-dev.txt
ruff check . && pytest -q
docker build -t demo-api . && docker run --rm -p 8000:8000 demo-api
curl http://127.0.0.1:8000/health
```

## What I would adapt for a real project
- Push the image to your registry (GHCR, ECR, ACR) and add a deploy job with an environment and required approvals
- Cloud authentication through OIDC instead of stored keys
- Image scanning and dependency updates (Dependabot)
- Reusable workflows when several repositories share the same steps

## License
MIT, see the repository root.
