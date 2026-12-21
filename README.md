# California housing price prediction

How accurately can geographic, household and income features estimate the median house value of a California district? This notebook compares three regressors using historical 1990 census data. Predictions describe districts, not individual homes or current market values.

## Analysis

1. Inspect distributions and correlations in `housing.csv`. The target is `median_house_value`.
2. Split the data into training and holdout sets with a fixed random seed and 20% held out.
3. Fit preprocessing on training rows. The scikit-learn workflow includes imputation, scaling and one-hot encoding.
4. Compare linear regression, random forest and gradient boosting using MAE, MSE, RMSE and R². Review the three model-specific output CSVs alongside the notebook.

## Reproduce locally

Use Python 3.11 in a fresh environment from the repository root.

```sh
python -m venv .venv
# Activate with .venv/Scripts/Activate.ps1 in PowerShell or source .venv/bin/activate on Unix
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
jupyter lab California_Housing_Price_Prediction.ipynb
```

Choose the environment's kernel and run all cells in order. Running the export cells overwrites the output CSVs. Use a clean working copy and compare the new results before committing them.

## File guide

- [Notebook](California_Housing_Price_Prediction.ipynb) — charts, preprocessing, model fitting and evaluation.
- `housing.csv` — source data. The three `*_output.csv` files contain model outputs.
- `requirements.txt` — proposed compatible package ranges for JupyterLab, NumPy, pandas, Matplotlib, seaborn and scikit-learn.
- `tests/` — input schema, positive target and notebook syntax checks. These checks do not train models.

## Limitations and next steps

The random holdout may contain districts near training observations. Compare geographically separated folds, report variation across folds and capture exact package versions after a clean run. Verify source provenance and reuse terms before redistribution.
