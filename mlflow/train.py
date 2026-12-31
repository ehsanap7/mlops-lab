"""Predict diabetes progression, one MLOps station at a time."""

import mlflow
import pandas as pd
from sklearn.datasets import load_diabetes
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import r2_score, root_mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

RANDOM_STATE = 42
TRACKING_URI = "sqlite:///mlflow.db"
EXPERIMENT = "diabetes"
RIDGE_ALPHAS = [1, 10, 100, 1000]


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


def candidate_models():
    """List the models to compare: a baseline, linear regression and four Ridge models."""
    models = {
        "baseline": DummyRegressor(strategy="mean"),
        "linear-regression": LinearRegression(),
    }
    for alpha in RIDGE_ALPHAS:
        models[f"ridge-{alpha}"] = Ridge(alpha=alpha)
    return models


def evaluate(model, X, y):  # noqa: N803
    """Measure how far the predictions are from the real scores."""
    predictions = model.predict(X)
    return {
        "rmse": root_mean_squared_error(y, predictions),
        "r2": r2_score(y, predictions),
    }


def train_and_track(name, regressor, X_train, y_train, X_val, y_val):  # noqa: N803
    """Train one model inside its own MLflow run and return its validation scores."""
    with mlflow.start_run(run_name=name):
        # Settings first, so they are saved even if the training fails.
        mlflow.log_params(
            {
                "model": type(regressor).__name__,
                "scaler": "StandardScaler",
                "random_state": RANDOM_STATE,
                "train_rows": len(X_train),
            }
        )
        if isinstance(regressor, Ridge):
            mlflow.log_param("alpha", regressor.alpha)

        model = make_pipeline(StandardScaler(), regressor)
        model.fit(X_train, y_train)

        metrics = evaluate(model, X_val, y_val)
        mlflow.log_metrics({f"val_{metric}": value for metric, value in metrics.items()})
        mlflow.sklearn.log_model(model, name="model", input_example=X_train.head(3))
    return metrics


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

    mlflow.set_tracking_uri(TRACKING_URI)
    mlflow.set_experiment(EXPERIMENT)

    results = {
        name: train_and_track(name, regressor, X_train, y_train, X_val, y_val)
        for name, regressor in candidate_models().items()
    }
    ranking = pd.DataFrame(results).T.sort_values("rmse")
    print("\nValidation results, best first:")
    print(ranking.round(3))
    print(f"\nBest model: {ranking.index[0]}")


if __name__ == "__main__":
    main()
