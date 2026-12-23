# Step 04: Hello World pipeline

Docs: [Hello World](https://docs.zenml.io/getting-started/hello-world) ·
[Steps & Pipelines](https://docs.zenml.io/concepts/steps_and_pipelines)

## What I learned

- **`@step` wraps a function.** ZenML records each call: inputs, outputs, status and duration.
  The return value is saved to the artifact store as an *artifact*, not just passed in memory.
- **`@pipeline` builds a graph.** When the pipeline function runs, `basic_step()` does not
  execute. It returns a placeholder for a future output. ZenML uses these placeholders to build
  a DAG of steps, then hands the DAG to the stack's orchestrator, which runs the steps.
- **Every execution is a pipeline run.** A run has a name, a status and an index, and links to
  each step run and its artifacts. Runs show up in the CLI and the dashboard.
- **Artifacts can be loaded back.** `run.steps["basic_step"].output.load()` reads the stored
  value from the artifact store, even from an earlier run.
- **The second run came from cache.** Running the same pipeline again with the same code and
  inputs did not re-execute `basic_step`: its status was `cached`, and ZenML reused the stored
  artifact. Caching is covered in depth in step 07.

## Commands

| Command                                         | What it does                                  |
|-------------------------------------------------|-----------------------------------------------|
| `uv run zenml login --local`                    | Starts the local server again after a reboot  |
| `uv run python lessons/04-hello-world/run.py`   | Runs the pipeline and loads the greeting back |
| `uv run zenml pipeline runs list`               | Lists all pipeline runs                       |

## Gotchas

- **The local server does not survive a reboot.** The client still points at
  `http://127.0.0.1:8237`, so every command fails with `Connection refused` until I run
  `zenml login --local` again.
- **The server is shared by every project.** My runs list also showed pipelines from earlier
  experiments, because the local server's database lives in the global config folder.
- **Lesson folders are not importable.** A folder like `04-hello-world` is not a valid Python
  package name, so the test loads `run.py` by file path with `zenml_lab.testing.load_lesson_module`.
- **Tests use a throwaway store.** `zenml/conftest.py` sets `ZENML_CONFIG_PATH` to a temporary
  folder before ZenML is imported, so tests never need the server and never add runs to my
  dashboard.

## Java comparison

| ZenML                                 | Java world                                             |
|---------------------------------------|--------------------------------------------------------|
| `@step` / `@pipeline` decorators      | Annotations plus an AOP proxy around the method        |
| Pipeline function building a DAG      | Building a Gradle task graph before any task runs      |
| Artifact store                        | Build outputs stored in Nexus instead of kept in memory |
| Cached step                           | Gradle's `UP-TO-DATE` / build cache                    |
| `pytest_configure` in `conftest.py`   | JUnit `@BeforeAll` for the whole test run              |
