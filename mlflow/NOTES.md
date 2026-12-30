# MLflow notes

## Pass 1: First run

**What I built:** one script, `train.py`, that splits the diabetes data, trains a model, measures it
and saves everything in MLflow.

| Station  | What it does                                                             |
|----------|--------------------------------------------------------------------------|
| 1. Data  | 442 patients split into train (265), validation (88) and test (89)       |
| 2. Train | `StandardScaler` + `LinearRegression` in one pipeline                    |
| 3. Track | params, metrics and the model saved in one run, experiment `diabetes`    |

**Result on validation:** RMSE 49.15, R2 0.581. The test data is still unused.

**What I learned**

- Validation is for choosing a model. Test is for one honest check at the end.
- Data leakage: the model gets information in training that it would not have in real life.
  The pipeline helps because the scaler learns from the training rows only.
- Params are the settings chosen before training. Metrics are the scores measured after it.
- Without params I can't repeat a run. Without the saved model I can't use it.
- Commit before an important run, because MLflow saves the Git commit with it.

**Run it** (from the `mlflow` folder)

```bash
uv sync
uv run train.py
uv run mlflow server --backend-store-uri sqlite:///mlflow.db --port 5001
```

Then open <http://127.0.0.1:5001>.
