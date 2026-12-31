# Retail Sales Analysis Dashboard

## Run locally
1. Install Python 3.
2. Open Command Prompt inside this project folder.
3. Install packages: `pip install -r requirements.txt`
4. Download the sample dataset: `python download_data.py`
5. Start dashboard: `streamlit run app.py`

## Dataset note
This project uses the Sample Superstore CSV hosted in a public GitHub repository. The commonly used copy has 9,994 rows and 13 columns. It does not include a date field, so time-based filtering is only available if you replace it with a suitable dated dataset. Confirm the dataset source and license with your teacher before final submission.

## Features
- Data cleaning with Pandas
- KPI cards
- Interactive category, numerical-range and text-search filters
- Ten chart types: pie, histogram, line, bar, scatter, box, heatmap, area, count plot and violin

## Important
The line and area charts use record sequence because this sample dataset has no date column. For a true time trend, use a dataset with a date/time column and obtain teacher approval.
