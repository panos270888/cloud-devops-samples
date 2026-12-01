# Azure DevOps multi-stage pipeline (YAML)

> **Sample / demo project.** A YAML pipeline for the small Flask API in [`../ci-cd-pipeline`](../ci-cd-pipeline). It is not client code.

## What it shows

| Stage | What happens |
|---|---|
| **Build and test** | Lint (`ruff`) and `pytest` on a Python 3.11 / 3.12 matrix, pip cache, test results published to the Tests tab, Docker image build and container smoke test |
| **Deploy to dev** | Runs after a successful build on `main`, through the `dev` environment |
| **Deploy to prod** | Runs after dev, through the `prod` environment with a **manual approval** check |

Good practices included:
- Path filters on `trigger` and `pr`, so the pipeline only runs when the project changes
- Step templates (`templates/`) instead of copy-pasted steps
- `Cache@2` for pip downloads, keyed on the requirements file
- Job timeouts, deployment jobs with environments (deployment history per environment)
- The deploy step is a placeholder (`echo`); in a real project it targets Azure Container Apps, AKS or App Service with a service connection

## Pipeline run

A successful run: build and test (3 jobs, tests published), deploy to dev, then deploy to prod after the approval check.

![Azure Pipelines run](docs/azure-pipelines-run.png)

## Files
```
azure-devops-pipeline/
├── azure-pipelines.yml
└── templates/
    ├── python-test.yml
    └── deploy.yml
```

## Set it up in your own organization
1. Azure DevOps → Pipelines → New pipeline → GitHub → select this repository
2. Choose "Existing Azure Pipelines YAML file" and `/azure-devops-pipeline/azure-pipelines.yml`
3. Pipelines → Environments: create `dev` and `prod`; on `prod` add Approvals and checks → Approvals
4. New Azure DevOps organizations may need a request for free Microsoft-hosted parallel jobs (or use a self-hosted agent)

## What I would adapt for a real project
- A service connection (workload identity federation) and a real deploy target
- Image push to Azure Container Registry, with vulnerability scanning
- Branch policies and required reviewers on `main`
- Variable groups or Key Vault for secrets

## License
MIT, see the repository root.
