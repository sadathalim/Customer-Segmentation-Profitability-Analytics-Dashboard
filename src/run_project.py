
import pandas as pd
from config import RAW_DIR, PROCESSED_DIR, OUTPUT_DIR
from generate_sample_data import create_sample_data
from data_quality import clean_customers, clean_accounts, clean_transactions, build_quality_report
from segmentation_logic import build_customer_metrics
from profitability_metrics import (
    build_segment_summary,
    build_branch_summary,
    build_top_customers,
    build_risk_customers,
    build_monthly_profitability,
)
from dashboard_builder import build_dashboard_files
from launch_dashboard import launch_dashboard

def run_pipeline() -> None:
    create_sample_data()

    raw_customers = pd.read_csv(RAW_DIR / "customers.csv")
    raw_accounts = pd.read_csv(RAW_DIR / "accounts.csv")
    raw_transactions = pd.read_csv(RAW_DIR / "transactions.csv")

    quality_report = build_quality_report(raw_customers, raw_accounts, raw_transactions)

    customers = clean_customers(raw_customers)
    accounts = clean_accounts(raw_accounts)
    transactions = clean_transactions(raw_transactions)

    customers.to_csv(PROCESSED_DIR / "customers_clean.csv", index=False)
    accounts.to_csv(PROCESSED_DIR / "accounts_clean.csv", index=False)
    transactions.to_csv(PROCESSED_DIR / "transactions_clean.csv", index=False)
    quality_report.to_csv(OUTPUT_DIR / "data_quality_report.csv", index=False)

    customer_metrics = build_customer_metrics(customers, accounts, transactions)
    segment_summary = build_segment_summary(customer_metrics)
    branch_summary = build_branch_summary(customer_metrics)
    top_customers = build_top_customers(customer_metrics)
    risk_customers = build_risk_customers(customer_metrics)
    monthly_profitability = build_monthly_profitability(transactions)

    customer_metrics.to_csv(OUTPUT_DIR / "customer_profitability_summary.csv", index=False)
    segment_summary.to_csv(OUTPUT_DIR / "segment_summary.csv", index=False)
    branch_summary.to_csv(OUTPUT_DIR / "branch_summary.csv", index=False)
    top_customers.to_csv(OUTPUT_DIR / "top_customers.csv", index=False)
    risk_customers.to_csv(OUTPUT_DIR / "risk_customers.csv", index=False)
    monthly_profitability.to_csv(OUTPUT_DIR / "monthly_profitability.csv", index=False)

    build_dashboard_files(
        segment_summary,
        branch_summary,
        top_customers,
        risk_customers,
        monthly_profitability,
        quality_report,
        customer_metrics,
    )

    print("Pipeline completed successfully.")
    print("Outputs created in data/output and dashboard/data")

if __name__ == "__main__":
    run_pipeline()
    launch_dashboard()
