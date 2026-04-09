import pandas as pd
from datetime import datetime
import os

# sample constants (from Excel assumptions)
VALUATION_DATE = datetime(2024, 12, 31)
SALARY_INCREASE_RATE = 0.05
RETIREMENT_AGE = 60

LOOKUP_TABLE = [
    {"age": 20, "qx": 0.0011520, "px": 0.9988480},
    {"age": 21, "qx": 0.0011520, "px": 0.9988480},
    {"age": 22, "qx": 0.0011520, "px": 0.9988480},
    {"age": 23, "qx": 0.0011520, "px": 0.9988480},
    {"age": 24, "qx": 0.0011520, "px": 0.9988480},

    {"age": 25, "qx": 0.0014130, "px": 0.9985870},
    {"age": 26, "qx": 0.0014915, "px": 0.9985085},
    {"age": 27, "qx": 0.0014915, "px": 0.9985085},
    {"age": 28, "qx": 0.0014915, "px": 0.9985085},
    {"age": 29, "qx": 0.0014915, "px": 0.9985085},

    {"age": 30, "qx": 0.0014915, "px": 0.9985085},
    {"age": 31, "qx": 0.0014915, "px": 0.9985085},
    {"age": 32, "qx": 0.0014915, "px": 0.9985085},
    {"age": 33, "qx": 0.0014915, "px": 0.9985085},
    {"age": 34, "qx": 0.0014915, "px": 0.9985085},

    {"age": 35, "qx": 0.0022895, "px": 0.9977105},
    {"age": 36, "qx": 0.0022895, "px": 0.9977105},
    {"age": 37, "qx": 0.0022895, "px": 0.9977105},
    {"age": 38, "qx": 0.0022895, "px": 0.9977105},
    {"age": 39, "qx": 0.0022895, "px": 0.9977105},

    {"age": 40, "qx": 0.0032110, "px": 0.9967890},
    {"age": 41, "qx": 0.0032110, "px": 0.9967890},
    {"age": 42, "qx": 0.0032110, "px": 0.9967890},
    {"age": 43, "qx": 0.0032110, "px": 0.9967890},
    {"age": 44, "qx": 0.0032110, "px": 0.9967890},

    {"age": 45, "qx": 0.0046265, "px": 0.9953735},
    {"age": 46, "qx": 0.0047482, "px": 0.9952518},
    {"age": 47, "qx": 0.0047483, "px": 0.9952517},
    {"age": 48, "qx": 0.0047483, "px": 0.9952517},
    {"age": 49, "qx": 0.0047483, "px": 0.9952517},

    {"age": 50, "qx": 0.0070590, "px": 0.9929410},
    {"age": 51, "qx": 0.0070590, "px": 0.9929410},
    {"age": 52, "qx": 0.0070590, "px": 0.9929410},
    {"age": 53, "qx": 0.0070590, "px": 0.9929410},
    {"age": 54, "qx": 0.0070590, "px": 0.9929410},

    {"age": 55, "qx": 0.0102863, "px": 0.9897137},
    {"age": 56, "qx": 0.0102863, "px": 0.9897137},
    {"age": 57, "qx": 0.0102863, "px": 0.9897137},
    {"age": 58, "qx": 0.0102863, "px": 0.9897137},
    {"age": 59, "qx": 0.0102863, "px": 0.9897137},

    {"age": 60, "qx": 0.0, "px": 1.0},
    {"age": 61, "qx": 0.0, "px": 1.0},
    {"age": 62, "qx": 0.0, "px": 1.0},
    {"age": 63, "qx": 0.0, "px": 1.0},
    {"age": 64, "qx": 0.0, "px": 1.0},
    {"age": 65, "qx": 0.0, "px": 1.0},
    {"age": 66, "qx": 0.0, "px": 1.0},
    {"age": 67, "qx": 0.0, "px": 1.0},
    {"age": 68, "qx": 0.0, "px": 1.0},
    {"age": 69, "qx": 0.0, "px": 1.0},
    {"age": 70, "qx": 0.0, "px": 1.0},
    {"age": 71, "qx": 0.0, "px": 1.0},
    {"age": 72, "qx": 0.0, "px": 1.0},
    {"age": 73, "qx": 0.0, "px": 1.0},
]

def get_prob(age):
    for row in LOOKUP_TABLE:
        if row["age"] == age:
            return row["qx"], row["px"]
    return 0, 1  # default

def process_file(file_path):
    df = pd.read_csv(file_path)

    # Clean salary
    df['salary'] = (
        df['salary']
        .astype(str)
        .str.replace(',', '')
        .str.strip()
    )
    df['salary'] = pd.to_numeric(df['salary'], errors='coerce')

    df['date_birth'] = pd.to_datetime(df['date_birth'])

    results = []

    for _, row in df.iterrows():

        current_age = (VALUATION_DATE - row['date_birth']).days // 365
        salary = row['salary']

        for age in range(current_age, RETIREMENT_AGE + 3):

            qx, px = get_prob(age)

            # salary grows each year
            years_passed = (age - current_age) + 1
            future_salary = salary * ((1 + SALARY_INCREASE_RATE) ** years_passed)

            expected_death = future_salary * qx * px

            results.append({
                "emp_id": row['emp_id'],
                "emp_name": row['emp_name'],
                "age": age,
                "future_salary": round(future_salary, 2),
                "survival": px,
                "death": qx,
                "expected_death_outflow": round(expected_death, 2)
            })

    output_df = pd.DataFrame(results)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"output_{timestamp}.csv"
    output_dir = os.path.join(os.path.dirname(file_path).replace('inputs', 'outputs'))

    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, filename)

    output_df.to_csv(output_path, index=False)

    return output_path, len(df), len(output_df)