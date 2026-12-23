# ZenML

> Learning [ZenML](https://www.zenml.io/) step by step, following the
> [official documentation](https://docs.zenml.io/).

## Purpose

ZenML is an open-source MLOps framework for writing ML workflows as portable pipelines. You
write steps and pipelines in plain Python once, then run them on different infrastructure
(local machine, Kubernetes, cloud orchestrators) by switching the *stack*, not the code.
Every run, artifact and model version is tracked automatically.

## Core concepts

*Filled in as the roadmap progresses.*

## Architecture

*Filled in as the lessons progress.*

## Setup

```bash
cd zenml
uv sync          # creates zenml/.venv from zenml/uv.lock
uv run pytest    # runs the smoke test and every lesson's tests
```

## Roadmap

My path from a first `@step` to a scheduled, deployed weather model. Steps with code or notes
have a folder under `lessons/`, named after the step number. Each step has its own GitHub issue
and branch.

### Foundations

Everything runs on my laptop. The goal is to think in steps, pipelines and artifacts.

| #  | Step                              | Folder                                   | Status |
|----|-----------------------------------|------------------------------------------|--------|
| 01 | Python you'll lean on             |                                          | 🟢 Done |
| 02 | What ZenML is, and isn't          |                                          | 🟢 Done |
| 03 | Install, init and dashboard       | [03-installation](lessons/03-installation/) | 🟢 Done |
| 04 | Hello World pipeline              | [04-hello-world](lessons/04-hello-world/)   | 🟢 Done |
| 05 | Steps in depth                    | [05-steps-in-depth](lessons/05-steps-in-depth/) | 🟢 Done |
| 06 | Artifacts and materializers       |                                          | ⚪ Planned |
| 07 | Caching                           |                                          | ⚪ Planned |
| 08 | Configuration                     |                                          | ⚪ Planned |
| 09 | Metadata, tags and visualizations |                                          | ⚪ Planned |

### A real ML pipeline

Rebuilding my weather project (predict tomorrow's high) the ZenML way.

| #  | Step                          | Folder | Status |
|----|-------------------------------|--------|--------|
| 10 | Training pipeline             |        | ⚪ Planned |
| 11 | Model Control Plane           |        | ⚪ Planned |
| 12 | Experiment tracking with MLflow |      | ⚪ Planned |
| 13 | Data validation               |        | ⚪ Planned |
| 14 | Inference pipeline            |        | ⚪ Planned |
| 15 | Promotion logic               |        | ⚪ Planned |

### Stacks and containers

Same code, different infrastructure. Builds on my Docker and Kubernetes learning.

| #  | Step                                   | Folder | Status |
|----|----------------------------------------|--------|--------|
| 16 | Stacks and components                  |        | ⚪ Planned |
| 17 | Containerize pipelines                 |        | ⚪ Planned |
| 18 | Local Docker orchestrator              |        | ⚪ Planned |
| 19 | ZenML server                           |        | ⚪ Planned |
| 20 | Secrets and service connectors         |        | ⚪ Planned |
| 21 | Remote stack                           |        | ⚪ Planned |
| 22 | Kubernetes orchestrator and resources  |        | ⚪ Planned |

### Production

Make it run on its own: versioned, served, scheduled and watched.

| #  | Step                            | Folder | Status |
|----|---------------------------------|--------|--------|
| 23 | Snapshots                       |        | ⚪ Planned |
| 24 | Deploy as an HTTP service       |        | ⚪ Planned |
| 25 | Scheduling                      |        | ⚪ Planned |
| 26 | Hooks and alerts                |        | ⚪ Planned |
| 27 | CI/CD                           |        | ⚪ Planned |
| 28 | Monitoring and retraining loop  |        | ⚪ Planned |

### Capstone

| #  | Step                                  | Folder | Status |
|----|---------------------------------------|--------|--------|
| 29 | Capstone: weather project, end to end |        | ⚪ Planned |
| 30 | Interview prep                        |        | ⚪ Planned |

Status: ⚪ Planned · 🟡 In progress · 🟢 Done
