# Sales Analytics Dashboard

An interactive sales analytics project built with Python, Pandas, Plotly and Streamlit. It analyzes four years of Superstore sales data (2014-2017) and turns it into a dashboard with filters, KPI cards, charts and downloadable reports.

**Live demo:** [Open the dashboard](https://sales-dashboard-qoinrhvr5hkurpghgxqzqt.streamlit.app)
![Dashboard top](screenshots/dashboard-top.png)
![Dashboard middle](screenshots/dashboard-middle.png)
![Dashboard bottom](screenshots/dashboard-bottom.png)

## What this project does

- Cleans and validates 9,994 sales records (missing values, duplicates, date types)
- Analyzes revenue trends, product performance and regional sales distribution
- Builds visualizations with Matplotlib, Seaborn and Plotly
- Generates monthly and product-wise Excel reports
- Serves everything in an interactive Streamlit dashboard with Year, Region and Category filters

## Key findings

- Total sales were about $2.30M with about $286K profit, a 12.5% profit margin
- Sales grew 29.5% in 2016 and 20.4% in 2017
- Discounts above 20% are associated with losses; the average profit per row turns negative from the 21-30% band onward
- Only three sub-categories lose money: Tables, Bookcases and Supplies
- Furniture has a 2.49% margin, compared with about 17% for Office Supplies and Technology
- The Central region has the highest average discount (24%) and the lowest margin (7.9%)
- Sales peak in September, November and December

## Tech stack

Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Streamlit, openpyxl, Jupyter

## Project structure

    sales-dashboard/
    ├── data/            raw and cleaned datasets
    ├── notebooks/       exploration, analysis, visualization, reports
    ├── reports/         charts (PNG) and the Excel report
    ├── screenshots/     dashboard screenshots
    ├── app.py           Streamlit dashboard
    └── requirements.txt

## How to run

1. Clone the repository and open the folder
2. Create and activate a virtual environment
3. Install the libraries: `pip install -r requirements.txt`
4. Start the dashboard: `streamlit run app.py`

## Data source

Superstore Sales dataset from Kaggle (by Vivek Chowdhury).

## Author

Mihir Singhal, B.Tech Data Science Engineering