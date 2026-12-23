# Step 05: Steps in depth

Docs: [Steps & Pipelines](https://docs.zenml.io/concepts/steps_and_pipelines) ·
[Artifacts](https://docs.zenml.io/concepts/artifacts)

A small temperature pipeline: load ten days of daily highs, split them in time order, and
average each part.

```text
load_temperatures ──daily_highs──▶ split_temperatures ──train──▶ average_temperature (train_mean)
                                     (test_size=0.3)  ──test───▶ average_temperature (test_mean)
```

## What I learned

- **Outputs feed inputs.** Passing one step's output into another step is all it takes to
  connect them. ZenML derives the order of the DAG from these data dependencies.
- **Artifacts vs. parameters.** An input that comes from another step (`temperatures`) is an
  *artifact*, saved in the artifact store and versioned. A plain value passed in the pipeline
  (`test_size=0.3`) is a *parameter*, recorded in the step's configuration. Both count when
  ZenML decides whether a step can come from cache.
- **Named outputs.** `Annotated[list[float], "train"]` gives an output a name. Without it,
  ZenML falls back to generic names such as `output_0` and `output_1`.
- **Several outputs.** Returning a `tuple` of annotated types gives a step several outputs, each
  stored as its own artifact. In the pipeline they unpack like a normal tuple:
  `train, test = split_temperatures(...)`.
- **Loading a named output.** `run.steps["split_temperatures"].outputs["train"][0].load()`.
  `outputs` maps each name to a *list* of artifact versions, hence the `[0]`.
- **Invocation ids.** Calling the same step twice in one pipeline creates two step runs. The
  `id="train_mean"` argument names each one; otherwise the second is called
  `average_temperature_2`.
- **Two levels of testing.** `step.entrypoint(...)` calls the plain function behind a step, with
  no ZenML run, which makes fast unit tests. Running the whole pipeline against a throwaway store
  checks the wiring: names, outputs and step ids.

## Commands

| Command                                             | What it does                              |
|-----------------------------------------------------|-------------------------------------------|
| `uv run python lessons/05-steps-in-depth/run.py`    | Runs the pipeline and prints each output  |
| `uv run pytest lessons/05-steps-in-depth -v`        | Runs this step's unit and pipeline tests  |

## Gotchas

- **Split time series in order.** Weather data must not be shuffled before splitting, or the
  model would "see the future". The latest days go to the test part.
- **`Annotated` is ignored by Python itself.** It only adds information to the type hint;
  ZenML is what reads the name.

## Java comparison

| ZenML                                     | Java world                                              |
|-------------------------------------------|---------------------------------------------------------|
| DAG derived from data dependencies        | Gradle deriving task order from task inputs and outputs |
| Several named outputs                     | A method returning a `record`, each field stored apart  |
| `Annotated[type, "name"]`                 | A type annotation carrying metadata, read via reflection |
| `step.entrypoint(...)` in a unit test     | Testing a bean with `new`, without the Spring context   |
