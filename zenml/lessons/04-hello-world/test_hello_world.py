"""Runs the Hello World pipeline and checks what ZenML recorded."""

from pathlib import Path

from zenml.enums import ExecutionStatus

from zenml_lab.testing import load_lesson_module

lesson = load_lesson_module(Path(__file__).with_name("run.py"))


def test_pipeline_run_completes() -> None:
    """A pipeline run finishes with the completed status."""
    run = lesson.basic_pipeline()
    assert run.status == ExecutionStatus.COMPLETED


def test_step_output_is_saved_as_artifact() -> None:
    """The step's return value can be loaded back from the artifact store."""
    run = lesson.basic_pipeline()
    assert run.steps["basic_step"].output.load() == "Hello World!"
