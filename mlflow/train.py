"""Predict diabetes progression, one MLOps station at a time."""

import mlflow
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

RANDOM_STATE = 42
TRACKING_URI = "sqlite:///mlflow.db"
EXPERIMENT = "diabetes"


def load_splits():
    """Load the data and split it into 60% train, 20% validation, 20% test."""
    X, y = load_diabetes(return_X_y=True, as_frame=True)  # noqa: N806

    # Cut 1: keep 60% for training, put 40% aside.
    X_train, X_rest, y_train, y_rest = train_test_split(  # noqa: N806
        X, y, test_size=0.4, random_state=RANDOM_STATE
    )
    # Cut 2: split the 40% in half, so 20% validation and 20% test.
    X_val, X_test, y_val, y_test = train_test_split(  # noqa: N806
        X_rest, y_rest, test_size=0.5, random_state=RANDOM_STATE
    )
    return X_train, X_val, X_test, y_train, y_val, y_test


def build_model():
    """Chain two steps: rescale the inputs, then fit a linear regression."""
    return make_pipeline(StandardScaler(), LinearRegression())


def evaluate(model, X, y):  # noqa: N803
    """Measure how far the predictions are from the real scores."""
    predictions = model.predict(X)
    return {
        "rmse": root_mean_squared_error(y, predictions),
        "r2": r2_score(y, predictions),
    }


def track(model, metrics, X_train):  # noqa: N803
    """Save the settings, the scores and the model in one MLflow run."""
    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment(EXPERIMENT)

    with mlflow.start_run(run_name="linear-regression") as run:
        mlflow.log_params(
            {
                "model": "LinearRegression",
                "scaler": "StandardScaler",
                "random_state": RANDOM_STATE,
                "train_rows": len(X_train),
            }
        )
        mlflow.log_metrics({f"val_{name}": value for name, value in metrics.items()})
        mlflow.sklearn.log_model(model, name="model", input_example=X_train.head(3))
    return run.info.run_id


def main():
    X_train, X_val, X_test, y_train, y_val, y_test = load_splits()  # noqa: N806

    print("Inputs:", list(X_train.columns))
    print("\nFirst 3 training rows:")
    print(X_train.head(3).round(3).assign(score=y_train.head(3)))

    total = len(X_train) + len(X_val) + len(X_test)
    summary = pd.DataFrame(
        {
            "rows": [len(y_train), len(y_val), len(y_test)],
            "share": [round(len(y) / total, 2) for y in (y_train, y_val, y_test)],
            "mean_score": [round(y.mean(), 1) for y in (y_train, y_val, y_test)],
        },
        index=["train", "validation", "test"],
    )
    print("\nSplits:")
    print(summary)

    model = build_model()
    model.fit(X_train, y_train)

    examples = pd.DataFrame({"real": y_val, "predicted": model.predict(X_val).round(1)})
    print("\nFirst 5 validation predictions:")
    print(examples.head(5))

    metrics = evaluate(model, X_val, y_val)
    print(f"\nValidation RMSE: {metrics['rmse']:.2f}")
    print(f"Validation R2:   {metrics['r2']:.3f}")

    run_id = track(model, metrics, X_train)
    print(f"\nSaved in MLflow, run id: {run_id}")


if __name__ == "__main__":
    main()
