import pandas as pd
from datetime import datetime
import os

# sample constants (from Excel assumptions)
VALUATION_DATE = datetime(2024, 12, 31)
SALARY_INCREASE_RATE = 0.05

def process_file(file_path):
    df = pd.read_csv(file_path)

    input_rows = len(df)

    # CLEAN salary column 👇
    df['salary'] = (
        df['salary']
        .astype(str)                # ensure string
        .str.replace(',', '')      # remove commas
        .str.strip()               # remove spaces
    )

    df['salary'] = pd.to_numeric(df['salary'], errors='coerce')

    # optional safety
    if df['salary'].isnull().any():
        raise Exception("Invalid salary values in CSV")

    # convert dates
    df['date_birth'] = pd.to_datetime(df['date_birth'])

    # age calculation
    df['age'] = (VALUATION_DATE - df['date_birth']).dt.days // 365

    # sample logic (replace with Excel logic)
    df['future_salary'] = df['salary'] * (1 + SALARY_INCREASE_RATE)
    df['expected_value'] = df['future_salary'] * 0.1  # dummy

    output_rows = len(df)

    output_path = file_path.replace('inputs', 'outputs')

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df.to_csv(output_path, index=False)

    return output_path, input_rows, output_rows