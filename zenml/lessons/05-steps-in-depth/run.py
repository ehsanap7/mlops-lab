"""Steps in depth: passing outputs between steps, parameters and named outputs."""

from typing import Annotated

from zenml import pipeline, step

DAILY_HIGHS = [12.1, 13.4, 11.8, 14.2, 15.0, 13.9, 12.7, 16.3, 15.8, 14.6]


@step
def load_temperatures() -> Annotated[list[float], "daily_highs"]:
    """Return ten days of daily high temperatures in °C."""
    return DAILY_HIGHS


@step
def split_temperatures(
    temperatures: list[float], test_size: float = 0.2
) -> tuple[Annotated[list[float], "train"], Annotated[list[float], "test"]]:
    """Split temperatures in time order, keeping the latest days for testing."""
    split_at = round(len(temperatures) * (1 - test_size))
    return temperatures[:split_at], temperatures[split_at:]


@step
def average_temperature(temperatures: list[float]) -> Annotated[float, "mean_high"]:
    """Return the mean of the given temperatures."""
    return sum(temperatures) / len(temperatures)


@pipeline
def temperature_pipeline(test_size: float = 0.2) -> None:
    """Load temperatures, split them, and average each part."""
    temperatures = load_temperatures()
    train, test = split_temperatures(temperatures, test_size=test_size)
    average_temperature(train, id="train_mean")
    average_temperature(test, id="test_mean")


if __name__ == "__main__":
    run = temperature_pipeline(test_size=0.3)
    split = run.steps["split_temperatures"]
    print(f"train: {split.outputs['train'][0].load()}")
    print(f"test:  {split.outputs['test'][0].load()}")
    print(f"mean high, train: {run.steps['train_mean'].output.load():.2f} °C")
    print(f"mean high, test:  {run.steps['test_mean'].output.load():.2f} °C")
