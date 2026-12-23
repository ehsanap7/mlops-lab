"""Tests the temperature steps on their own and inside the pipeline."""

from pathlib import Path

from zenml_lab.testing import load_lesson_module

lesson = load_lesson_module(Path(__file__).with_name("run.py"))


def test_split_keeps_latest_days_for_testing() -> None:
    """The split keeps time order and puts the most recent days in the test part."""
    train, test = lesson.split_temperatures.entrypoint([1.0, 2.0, 3.0, 4.0, 5.0], test_size=0.4)
    assert (train, test) == ([1.0, 2.0, 3.0], [4.0, 5.0])


def test_average_temperature() -> None:
    """The average step returns the arithmetic mean."""
    assert lesson.average_temperature.entrypoint([10.0, 20.0]) == 15.0


def test_pipeline_stores_named_outputs() -> None:
    """The split step's two outputs are stored under their annotated names."""
    run = lesson.temperature_pipeline(test_size=0.3)
    outputs = run.steps["split_temperatures"].outputs
    assert set(outputs) == {"train", "test"}
    assert len(outputs["train"][0].load()) == 7


def test_each_step_invocation_gets_its_own_id() -> None:
    """Calling the same step twice creates two step runs, named by their ids."""
    run = lesson.temperature_pipeline()
    assert {"train_mean", "test_mean"} <= set(run.steps)
