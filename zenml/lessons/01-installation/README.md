# Lesson 01: Installation and local server

Docs: [Installation](https://docs.zenml.io/getting-started/installation) ·
[Welcome to ZenML](https://docs.zenml.io/getting-started/introduction)

## What I learned

- **Client vs. server.** ZenML has two halves. The *client* is the Python package and the
  `zenml` CLI that I use to write and run pipelines. The *server* is a web service with a
  database that records every pipeline, run, artifact and model, and serves the dashboard.
- **Package extras.** `zenml` alone is only the client and needs a deployed server.
  `zenml[local]` adds a local SQLite store. `zenml[server]` also adds the FastAPI server and
  the dashboard, which is what I installed.
- **Local mode.** `zenml login --local` starts the server as a background daemon on
  `http://127.0.0.1:8237`, backed by SQLite, and connects the client to it. In production
  the same client connects to a remote server, and the pipeline code does not change.
- **Global config vs. repository.** ZenML keeps its state per user, in
  `~/Library/Application Support/zenml` on macOS, shared by every project on the machine.
  `zenml init` turns a folder into a ZenML repository (`.zen/`), so its active stack and
  project apply only inside that folder.
- **Stacks.** A stack is the infrastructure a pipeline runs on. The `default` stack has a
  local orchestrator (runs steps on my machine) and a local artifact store (a folder on disk).

## Commands

| Command                              | What it does                                              |
|--------------------------------------|-----------------------------------------------------------|
| `uv add "zenml[server]"`             | Adds ZenML to `pyproject.toml`, pins it in `uv.lock`, installs it |
| `uv run zenml version`               | Prints the installed ZenML version                        |
| `uv run zenml login --local`         | Starts the local server and dashboard, connects to it     |
| `uv run zenml status`                | Shows the server, user, project, stack and config paths   |
| `uv run zenml stack list`            | Lists registered stacks; `●` marks the active one         |
| `uv run zenml init`                  | Makes the current folder a ZenML repository (`.zen/`)     |
| `uv run zenml stack set default`     | Sets the active stack for this repository                 |
| `uv run zenml logout --local`        | Stops the local server                                    |

## Gotchas

- **Quote the extras in zsh.** `uv add zenml[server]` fails with `no matches found`, because
  zsh reads `[...]` as a filename pattern. Use `"zenml[server]"`.
- **Apple Silicon.** The docs set `OBJC_DISABLE_INITIALIZE_FORK_SAFETY=YES` before starting
  the local server, because a forked Python process can crash in macOS system libraries.
- **A leftover global stack was active.** A stack from an earlier experiment (`mlflow_stack`)
  was still the global active stack. `zenml init` plus `zenml stack set default` fixed it for
  this repository without touching the global setup.
- **`.zen/` is not committed.** It only holds machine-specific IDs.

## Java comparison

| ZenML                          | Java world                                      |
|--------------------------------|-------------------------------------------------|
| Client + server                | Maven build talking to Jenkins or Nexus         |
| Package extras (`[server]`)    | Optional dependencies or Maven profiles         |
| Local SQLite store             | Embedded H2 database instead of Postgres        |
| Global config folder           | `~/.m2/settings.xml` or `~/.gradle`             |
| Repository config (`.zen/`)    | Project-level settings overriding user settings |
