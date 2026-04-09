# Cashflow Application

## UI Showcase
<img src="screenshots/upload.png" width="328" alt="Upload Page">
<img src="screenshots/history.png" alt="History Page">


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

The Cashflow Application is a Django-based web tool for automating financial dataset processing, focusing on employee data for cash flow projections. It allows users to upload CSV files with demographic and financial information, processes them to calculate ages and projected salaries, and provides downloadable output files.

### Project Structure
- **config/**: Contains Django configuration files including settings.py (app settings, database config), urls.py (URL routing), and other core Django files.
- **processor/**: The main Django app with models.py (database models for processing history), views.py (request handling), forms.py (upload forms), services.py (data processing logic), and templates/ (HTML templates for UI).
- **media/**: Directory for file uploads and outputs, with subfolders inputs/ (uploaded CSV files) and outputs/ (processed results).
- **manage.py**: Django's command-line utility for administrative tasks like running the server or migrations.
- **db.sqlite3**: SQLite database file storing application data and processing history.
- **README.md**: This documentation file.

Key files and their importance:
- **processor/models.py**: Defines the data models for tracking file uploads and processing results, crucial for database interactions.
- **processor/views.py**: Handles HTTP requests, file uploads, and rendering responses; central to the app's functionality.
- **processor/services.py**: Contains the core business logic for data cleaning, age calculation, and salary projections using pandas.
- **processor/forms.py**: Manages form validation for file uploads, ensuring data integrity.
- **config/settings.py**: Configures Django settings, installed apps, and database connections.

## Sample Input & Output

### Input
The input CSV contains employee data with the following columns: emp_id, emp_name, date_birth, date_joining, salary.

First 7 rows:

| emp_id | emp_name | date_birth | date_joining | salary |
|--------|----------|------------|--------------|--------|
| 1 | Employee 1 | 1989-02-07 | 2024-02-07 | " 11,280 " |
| 2 | Employee 2 | 2001-04-08 | 2024-06-02 | " 8,030 " |
| 3 | Employee 3 | 1983-12-30 | 2024-07-03 | " 2,517 " |
| 4 | Employee 4 | 1993-02-28 | 2024-12-15 | " 11,891 " |
| 5 | Employee 5 | 1980-09-09 | 2013-09-01 | " 6,699 " |
| 6 | Employee 6 | 1984-12-21 | 2008-02-01 | " 10,115 " |
| 7 | Employee 7 | 1972-09-15 | 2020-04-01 | " 3,111 " |

### Sample Output CSV
The processed output includes columns for employee ID, name, age, future salary, survival probability, death probability, and expected death outflow.

First 50 rows:

| emp_id | emp_name | age | future_salary | survival | death | expected_death_outflow |
|--------|----------|-----|---------------|----------|-------|-------------------------|
| 1 | Employee 1 | 35 | 11844.0 | 0.9977105 | 0.0022895 | 27.05 |
| 1 | Employee 1 | 36 | 12436.2 | 0.9977105 | 0.0022895 | 28.41 |
| 1 | Employee 1 | 37 | 13058.01 | 0.9977105 | 0.0022895 | 29.83 |
| 1 | Employee 1 | 38 | 13710.91 | 0.9977105 | 0.0022895 | 31.32 |
| 1 | Employee 1 | 39 | 14396.46 | 0.9977105 | 0.0022895 | 32.89 |
| 1 | Employee 1 | 40 | 15116.28 | 0.996789 | 0.003211 | 48.38 |
| 1 | Employee 1 | 41 | 15872.09 | 0.996789 | 0.003211 | 50.8 |
| 1 | Employee 1 | 42 | 16665.7 | 0.996789 | 0.003211 | 53.34 |
| 1 | Employee 1 | 43 | 17498.98 | 0.996789 | 0.003211 | 56.01 |
| 1 | Employee 1 | 44 | 18373.93 | 0.996789 | 0.003211 | 58.81 |
| 1 | Employee 1 | 45 | 19292.63 | 0.9953735 | 0.0046265 | 88.84 |
| 1 | Employee 1 | 46 | 20257.26 | 0.9952518 | 0.0047482 | 95.73 |
| 1 | Employee 1 | 47 | 21270.12 | 0.9952517 | 0.0047483 | 100.52 |
| 1 | Employee 1 | 48 | 22333.63 | 0.9952517 | 0.0047483 | 105.54 |
| 1 | Employee 1 | 49 | 23450.31 | 0.9952517 | 0.0047483 | 110.82 |
| 1 | Employee 1 | 50 | 24622.83 | 0.992941 | 0.007059 | 172.59 |
| 1 | Employee 1 | 51 | 25853.97 | 0.992941 | 0.007059 | 181.21 |
| 1 | Employee 1 | 52 | 27146.66 | 0.992941 | 0.007059 | 190.28 |
| 1 | Employee 1 | 53 | 28504.0 | 0.992941 | 0.007059 | 199.79 |
| 1 | Employee 1 | 54 | 29929.2 | 0.992941 | 0.007059 | 209.78 |
| 1 | Employee 1 | 55 | 31425.66 | 0.9897137 | 0.0102863 | 319.93 |
| 1 | Employee 1 | 56 | 32996.94 | 0.9897137 | 0.0102863 | 335.93 |
| 1 | Employee 1 | 57 | 34646.79 | 0.9897137 | 0.0102863 | 352.72 |
| 1 | Employee 1 | 58 | 36379.13 | 0.9897137 | 0.0102863 | 370.36 |
| 1 | Employee 1 | 59 | 38198.08 | 0.9897137 | 0.0102863 | 388.88 |
| 1 | Employee 1 | 60 | 40107.99 | 1.0 | 0.0 | 0.0 |
| 1 | Employee 1 | 61 | 42113.39 | 1.0 | 0.0 | 0.0 |
| 1 | Employee 1 | 62 | 44219.06 | 1.0 | 0.0 | 0.0 |
| 2 | Employee 2 | 23 | 8431.5 | 0.998848 | 0.001152 | 9.7 |
| 2 | Employee 2 | 24 | 8853.08 | 0.998848 | 0.001152 | 10.19 |
| 2 | Employee 2 | 25 | 9295.73 | 0.998587 | 0.001413 | 13.12 |
| 2 | Employee 2 | 26 | 9760.52 | 0.9985085 | 0.0014915 | 14.54 |
| 2 | Employee 2 | 27 | 10248.54 | 0.9985085 | 0.0014915 | 15.26 |
| 2 | Employee 2 | 28 | 10760.97 | 0.9985085 | 0.0014915 | 16.03 |
| 2 | Employee 2 | 29 | 11299.02 | 0.9985085 | 0.0014915 | 16.83 |
| 2 | Employee 2 | 30 | 11863.97 | 0.9985085 | 0.0014915 | 17.67 |
| 2 | Employee 2 | 31 | 12457.17 | 0.9985085 | 0.0014915 | 18.55 |
| 2 | Employee 2 | 32 | 13080.02 | 0.9985085 | 0.0014915 | 19.48 |
| 2 | Employee 2 | 33 | 13734.03 | 0.9985085 | 0.0014915 | 20.45 |
| 2 | Employee 2 | 34 | 14420.73 | 0.9985085 | 0.0014915 | 21.48 |
| 2 | Employee 2 | 35 | 15141.76 | 0.9977105 | 0.0022895 | 34.59 |
| 2 | Employee 2 | 36 | 15898.85 | 0.9977105 | 0.0022895 | 36.32 |
| 2 | Employee 2 | 37 | 16693.79 | 0.9977105 | 0.0022895 | 38.13 |
| 2 | Employee 2 | 38 | 17528.48 | 0.9977105 | 0.0022895 | 40.04 |
| 2 | Employee 2 | 39 | 18404.91 | 0.9977105 | 0.0022895 | 42.04 |
| 2 | Employee 2 | 40 | 19325.15 | 0.996789 | 0.003211 | 61.85 |
| 2 | Employee 2 | 41 | 20291.41 | 0.996789 | 0.003211 | 64.95 |
| 2 | Employee 2 | 42 | 21305.98 | 0.996789 | 0.003211 | 68.19 |
| 2 | Employee 2 | 43 | 22371.28 | 0.996789 | 0.003211 | 71.6 |
| 2 | Employee 2 | 44 | 23489.84 | 0.996789 | 0.003211 | 75.18 |
