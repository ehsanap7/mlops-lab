"""Hello World: the smallest ZenML pipeline, from the docs' Hello World page."""

from zenml import pipeline, step


@step
def basic_step() -> str:
    """Return a greeting message."""
    return "Hello World!"


@pipeline
def basic_pipeline() -> str:
    """Run a single step that produces a greeting."""
    greeting = basic_step()
    return greeting


if __name__ == "__main__":
    run = basic_pipeline()
    print(f"Run {run.name} finished with status: {run.status}")
    print(f"Greeting artifact: {run.steps['basic_step'].output.load()}")
