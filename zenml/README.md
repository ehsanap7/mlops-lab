# ZenML

> Learning [ZenML](https://www.zenml.io/) step by step, following the
> [official documentation](https://docs.zenml.io/).

## Purpose

ZenML is an open-source MLOps framework for writing ML workflows as portable pipelines. You
write steps and pipelines in plain Python once, then run them on different infrastructure
(local machine, Kubernetes, cloud orchestrators) by switching the *stack*, not the code.
Every run, artifact and model version is tracked automatically.

## Core concepts

*Filled in during [Lesson 03](#lessons).*

## Architecture

*Filled in as the lessons progress.*

## Setup

```bash
cd zenml
uv sync          # creates zenml/.venv from zenml/uv.lock
uv run pytest    # runs the smoke test and every lesson's tests
```

## Lessons

Each lesson has its own folder under `lessons/`, its own GitHub issue and its own branch.

| #  | Lesson            | Docs                                                                                               | Status |
|----|-------------------|----------------------------------------------------------------------------------------------------|--------|
| 01 | Installation      | [Installation](https://docs.zenml.io/getting-started/installation)                                 | 🟢 Done    |
| 02 | Hello World       | [Hello World](https://docs.zenml.io/getting-started/hello-world)                                   | ⚪ Planned |
| 03 | Core concepts     | [Core Concepts](https://docs.zenml.io/getting-started/core-concepts)                               | ⚪ Planned |
| 04 | First ML pipeline | [Create an ML pipeline](https://docs.zenml.io/user-guides/starter-guide/create-an-ml-pipeline)     | ⚪ Planned |
| 05 | Caching           | [Cache previous executions](https://docs.zenml.io/user-guides/starter-guide/cache-previous-executions) | ⚪ Planned |
| 06 | Artifacts         | [Manage artifacts](https://docs.zenml.io/user-guides/starter-guide/manage-artifacts)               | ⚪ Planned |
| 07 | Models            | [Track ML models](https://docs.zenml.io/user-guides/starter-guide/track-ml-models)                 | ⚪ Planned |
| 08 | Starter project   | [A starter project](https://docs.zenml.io/user-guides/starter-guide/starter-project)               | ⚪ Planned |

Status: ⚪ Planned · 🟡 In progress · 🟢 Done
