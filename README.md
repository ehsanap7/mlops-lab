# mlops-lab

[![CI](https://github.com/ehsanap7/mlops-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/ehsanap7/mlops-lab/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.13-blue)
[![uv](https://img.shields.io/badge/managed%20with-uv-purple)](https://docs.astral.sh/uv/)
[![Ruff](https://img.shields.io/badge/lint-ruff-orange)](https://docs.astral.sh/ruff/)
![License](https://img.shields.io/badge/license-MIT-green)

A hands-on lab where I learn modern MLOps tools one at a time, following each tool's official
documentation, and build production-oriented ML engineering skills along the way.

## Objectives

- Learn each MLOps tool from its official docs, one small, reviewed step at a time.
- Understand *why* each tool exists and where it fits in the ML lifecycle, not only how to run it.
- Practise a professional engineering workflow: issues, branches, pull requests, CI and code review.
- Combine the tools later into realistic end-to-end MLOps projects.

## Tools and status

| Tool                                              | Area                              | Status         |
|---------------------------------------------------|-----------------------------------|----------------|
| [ZenML](zenml/)                                   | ML pipelines and orchestration    | 🟡 In progress |
| [MLflow](https://mlflow.org/)                     | Experiment tracking, model registry | ⚪ Planned    |
| [Prefect](https://www.prefect.io/)                | Workflow orchestration            | ⚪ Planned     |
| [Apache Airflow](https://airflow.apache.org/)     | Workflow orchestration            | ⚪ Planned     |
| [DVC](https://dvc.org/)                           | Data and model versioning         | ⚪ Planned     |
| [Evidently AI](https://www.evidentlyai.com/)      | Data and model monitoring         | ⚪ Planned     |
| [MinIO](https://min.io/)                          | S3-compatible object storage      | ⚪ Planned     |
| [Docker](docker/)                                 | Containerization                  | 🟡 In progress |
| [Kubernetes](https://kubernetes.io/)              | Container orchestration           | ⚪ Planned     |

Status: ⚪ Planned · 🟡 In progress · 🟢 Done

## Repository structure

```text
mlops-lab/
├── zenml/                    # ZenML: its own uv project
│   ├── pyproject.toml        # ZenML dependencies, pinned in zenml/uv.lock
│   ├── README.md             # concepts, architecture, setup, lesson index
│   ├── lessons/              # one folder per roadmap step (03-installation, 04-hello-world, ...)
│   ├── src/zenml_lab/        # helpers shared across lessons
│   └── tests/
├── docker/                   # Docker: one build context per lesson
│   ├── README.md             # setup, lesson index
│   └── lessons/              # one folder per lesson, each with its own Dockerfile
├── integrations/             # later: projects that combine several tools
├── .github/                  # CI workflow, issue and PR templates
├── pyproject.toml            # repo-wide dev tools (Ruff, pre-commit) and shared Ruff config
├── .pre-commit-config.yaml
└── README.md
```

### Design decisions

- **One independent uv project per Python tool.** Each one has its own `pyproject.toml` and
  `uv.lock`. MLOps tools often pin conflicting versions of shared libraries (for example,
  Airflow and ZenML), so separate lockfiles keep each tool installable on its own.
- **Root project = tooling only.** The root `pyproject.toml` holds Ruff and pre-commit and
  the shared lint configuration, which every tool project extends. It contains no code.
- **Docker lessons are build contexts.** `docker/` is not a uv project: each lesson folder holds
  its own `Dockerfile` and app, and dependencies are installed inside the image.
- **Lessons follow the docs.** Each lesson maps to a page of the tool's official
  documentation and lives in its own numbered folder.

## Getting started

Requirements: [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git.
uv installs Python 3.13 automatically if it is missing.

```bash
git clone https://github.com/ehsanap7/mlops-lab.git
cd mlops-lab
uv sync                          # repo-wide dev tools
uv run pre-commit install        # run Ruff and file checks on every commit
```

Work inside one tool:

```bash
cd zenml
uv sync                          # the tool's own environment
uv run pytest
```

## Workflow

Every lesson goes through the same flow:

```text
Issue → branch (learn/<issue>-<topic>) → small commits → pull request → CI → squash-merge
```

- Conventional Commits (`feat:`, `docs:`, `test:`, `chore:`, `ci:`, ...).
- CI runs pre-commit (Ruff and file checks) and each tool's tests on every pull request.
- `master` is protected: changes land only through pull requests with green CI.

## Learning roadmap

1. **ZenML:** pipelines, steps, artifacts, stacks, caching and model tracking.
2. **MLflow:** experiment tracking and model registry, then ZenML + MLflow.
3. **DVC:** versioning data and models.
4. **MinIO:** S3-compatible storage for artifacts and data.
5. **Prefect and Apache Airflow:** general-purpose workflow orchestration, compared with ZenML.
6. **Evidently AI:** data drift and model monitoring.
7. **Docker and Kubernetes:** containers for training and serving, then running them on a cluster.
   Docker runs in parallel with ZenML.
8. **Integrations:** an end-to-end project that combines the tools.

## License

[MIT](LICENSE)
