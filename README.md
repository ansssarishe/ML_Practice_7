# Practical Task 7 — Batch Prediction

Predicts if a Titanic passenger survived. Data and predictions are stored in a SQLite database.

- `p7.ipynb` trains the model and creates the database
- `batch_predict.py` predicts new rows from `input_data` and saves them to `predictions`, every 5 minutes

## Run

    pip install -r requirements.txt

1. Run all cells in `p7.ipynb`
2. `python batch_predict.py`
