# Cashflow Application

## Setup and Installation
To run this project locally, make sure you have **Python 3.14.x** installed. The core dependencies include **Django 6.0** and **pandas 3.0**. Follow these steps to clone and start the project:

```bash
# 1. Clone the repository
git clone https://github.com/tahaali54/cashflow_app.git
cd cashflow_app

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

# 3. Install packages (assuming requirements are generated, or install manually)
pip install django pandas numpy

# 4. Apply migrations
python manage.py migrate

# 5. Run the development server
python manage.py runserver
```

## About Project

The Cashflow Application is a Django-based tool designed to automate dataset processing, specifically geared toward financial projections based on employee or personnel data. Users can upload a CSV file containing demographic and financial data—such as birth dates and current salaries. The application stores a record of every file processed (the input), maintaining an execution history that tracks metrics like row counts and final success statuses.

Behind the scenes, the tool relies on the `pandas` library to perform data-cleansing and transformation. After parsing the input structure, it sanitizes the salary columns, calculates an individual's current age against a fixed valuation date, and computes projected `future_salary` values based on a pre-assigned increment rate (5%). The resulting calculated dataset is saved as an output file for the user to review. This acts as a foundation for running high-volume cash flow calculations typically modeled in spreadsheet software.
