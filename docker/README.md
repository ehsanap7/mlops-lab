# Docker

> Learning [Docker](https://www.docker.com/) step by step, following the
> [official documentation](https://docs.docker.com/), with a focus on ML engineering.

## Purpose

Docker packages an application together with its runtime and dependencies into an *image*, and
runs that image as an isolated *container*. For ML this means a training job or a model API
runs the same way on my laptop, in CI and on a cluster.

## Setup

Requirements: [Docker Desktop](https://docs.docker.com/desktop/) (or Docker Engine), running.

```bash
docker version    # prints a Client and a Server section when the daemon is running
```

Each lesson is self-contained: its folder is the build context, with its own `Dockerfile`.

## Lessons

Each lesson has its own folder under `lessons/`, its own GitHub issue and its own branch.

### Stage 1: Basics

| #  | Lesson                      | Docs                                                                                  | Status     |
|----|-----------------------------|---------------------------------------------------------------------------------------|------------|
| 01 | Hello World Python          | [Write your first Dockerfile](https://docs.docker.com/learn/content/write-your-first-dockerfile/) | ⚪ Planned |
| 02 | Container lifecycle and CLI | [docker container](https://docs.docker.com/reference/cli/docker/container/)           | ⚪ Planned |
| 03 | Dockerfile in depth         | [Dockerfile reference](https://docs.docker.com/reference/dockerfile/)                 | ⚪ Planned |

### Stage 2: Real apps

| #  | Lesson                    | Docs                                                                                       | Status     |
|----|---------------------------|--------------------------------------------------------------------------------------------|------------|
| 04 | Ports and networking      | [Networking](https://docs.docker.com/engine/network/)                                      | ⚪ Planned |
| 05 | Volumes and bind mounts   | [Storage](https://docs.docker.com/engine/storage/)                                         | ⚪ Planned |
| 06 | Configuration and secrets | [Environment variables](https://docs.docker.com/compose/how-tos/environment-variables/)    | ⚪ Planned |
| 07 | Docker Compose            | [Compose](https://docs.docker.com/compose/)                                                | ⚪ Planned |

### Stage 3: Docker for ML

| #  | Lesson                         | Docs                                                                         | Status     |
|----|--------------------------------|------------------------------------------------------------------------------|------------|
| 08 | Image size and reproducibility | [Multi-stage builds](https://docs.docker.com/build/building/multi-stage/)    | ⚪ Planned |
| 09 | Packaging a model              | [HEALTHCHECK](https://docs.docker.com/reference/dockerfile/#healthcheck)     | ⚪ Planned |
| 10 | GPU containers                 | [GPU access](https://docs.docker.com/engine/containers/gpu/)                 | ⚪ Planned |
| 11 | Security basics                | [Security](https://docs.docker.com/engine/security/)                         | ⚪ Planned |

### Stage 4: Shipping

| #  | Lesson                          | Docs                                                                                    | Status     |
|----|---------------------------------|-----------------------------------------------------------------------------------------|------------|
| 12 | Registries and tagging          | [Repositories](https://docs.docker.com/docker-hub/repos/)                               | ⚪ Planned |
| 13 | CI/CD and multi-platform builds | [GitHub Actions](https://docs.docker.com/build/ci/github-actions/)                      | ⚪ Planned |
| 14 | Bridge to Kubernetes            | [Deployments](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/)    | ⚪ Planned |

### Capstone

Dockerize a weather-forecast project: a training container that writes the model to a volume, a
FastAPI container that predicts tomorrow's high, and Compose to run both. Then push the images to
a registry and deploy them to Kubernetes. ⚪ Planned

Status: ⚪ Planned · 🟡 In progress · 🟢 Done
