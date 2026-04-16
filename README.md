# Customer Segmentation and Profitability Analytics Dashboard for Banking

## Overview
This project shows how I built an end to end analytics solution to understand customer behavior, customer value, and profitability trends in a banking environment. The goal was to take raw banking style data, process it in a structured way, create meaningful customer segments, calculate profitability metrics, and present the results in a clean dashboard.

The project is designed around the kind of work I have done in business intelligence, reporting, SQL analysis, Python based data processing, ETL support, financial analysis, KPI reporting, and dashboard development.

## Problem Statement
In many banking environments, customer level data is available across accounts, balances, transactions, and product activity, but it is not always shaped into a format that business users can easily consume. Teams often spend too much time preparing data manually before they can answer simple questions such as which customers are the most profitable, which branches are driving the best outcomes, and which segments need closer attention.

The objective of this project was to create a single workflow that turns raw customer and transaction data into business ready outputs for reporting and decision making.

## Solution Approach
I designed this project as a complete analytics workflow that includes sample data generation, data cleaning, validation checks, customer segmentation, profitability analysis, KPI reporting, and a dashboard layer.

The flow is simple and practical. First, sample customer and transaction data is created. Next, the data is cleaned and validated. After that, customer level metrics are calculated, segment labels are assigned, and profitability measures are derived. Finally, the project prepares both CSV and JSON outputs so the dashboard can render interactive charts and tables.

## Tech Stack
Python using Pandas and NumPy is used for data processing and analytics.  
SQL is used for reporting style queries and business calculations.  
HTML, CSS, and JavaScript are used for the dashboard layer.  
The project uses a simple ETL style structure with raw, processed, and output folders.  

## Project Structure
```text
customer-segmentation-profitability-dashboard/
├── dashboard/
│   ├── index.html
│   ├── css/
│   │   └── styles.css
│   ├── js/
│   │   └── app.js
│   └── data/
├── data/
│   ├── raw/
│   ├── processed/
│   └── output/
├── docs/
├── sql/
│   └── segmentation_queries.sql
├── src/
│   ├── config.py
│   ├── generate_sample_data.py
│   ├── data_quality.py
│   ├── segmentation_logic.py
│   ├── profitability_metrics.py
│   ├── dashboard_builder.py
│   ├── launch_dashboard.py
│   └── run_project.py
├── requirements.txt
└── README.md
```

## Main Outputs
When the project runs, it creates cleaned and analytics ready files in the output folders. It also prepares dashboard JSON files that are used by the front end.

Important outputs include customer profitability summary, segment level performance, branch summary, top customers by profitability, at risk customer list, data quality summary, and dashboard data files.

## How to Run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src\run_project.py
```

Once the project runs, it starts a local server and opens the dashboard in your browser.

## Dashboard Highlights
The dashboard shows customer segment mix, profitability by segment, branch performance, top customers by profit contribution, and an at risk customer table. It is designed to look clean and business friendly.

## Why This Project Matters
This project demonstrates practical strengths in SQL, Python, ETL thinking, KPI reporting, dashboard development, financial analytics, customer analysis, and data quality support. It is a good example of how I approach business reporting problems by combining technical implementation with business focused outputs.
