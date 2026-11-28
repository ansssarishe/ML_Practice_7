import time
import sqlite3
from datetime import datetime
import joblib
import pandas as pd

features = ['pclass', 'sex', 'age', 'sibsp', 'parch', 'fare']


def run_batch():
    conn = sqlite3.connect('data/titanic.db')

    # only rows without a prediction yet
    df = pd.read_sql('''
        SELECT input_data.* FROM input_data
        LEFT JOIN predictions ON input_data.id = predictions.id
        WHERE predictions.id IS NULL
    ''', conn)

    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    if len(df) > 0:
        model = joblib.load('model.joblib')
        result = pd.DataFrame({
            'id': df['id'],
            'prediction': model.predict(df[features]),
            'prediction_timestamp': now
        })
        result.to_sql('predictions', conn, if_exists='append', index=False)
        conn.commit()

    print(now, '-', len(df), 'new predictions')
    conn.close()


# run every 5 minutes
while True:
    run_batch()
    time.sleep(5 * 60)
