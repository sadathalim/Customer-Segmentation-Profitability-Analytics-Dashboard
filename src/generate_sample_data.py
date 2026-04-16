
import numpy as np
import pandas as pd
from config import RAW_DIR

def create_sample_data(seed: int = 42) -> None:
    rng = np.random.default_rng(seed)

    branches = ["Birmingham", "Montgomery", "Mobile", "Huntsville", "Tuscaloosa"]
    segment_hints = ["Retail", "Affluent", "Small Business"]
    product_types = ["Checking", "Savings", "Credit Card", "Loan"]
    customer_rows = []
    transaction_rows = []
    account_rows = []

    customer_count = 280

    for idx in range(1, customer_count + 1):
        customer_id = f"CUST{idx:04d}"
        customer_name = f"Customer {idx}"
        branch = str(rng.choice(branches))
        segment_hint = str(rng.choice(segment_hints, p=[0.56, 0.24, 0.20]))
        tenure_months = int(rng.integers(6, 121))
        product_count = int(rng.integers(1, 5))
        credit_score = int(rng.integers(580, 841))
        monthly_income = int(rng.integers(2500, 18000))
        customer_rows.append({
            "customer_id": customer_id,
            "customer_name": customer_name,
            "branch": branch,
            "segment_hint": segment_hint,
            "tenure_months": tenure_months,
            "product_count": product_count,
            "credit_score": credit_score,
            "monthly_income": monthly_income
        })

        account_rows.append({
            "account_id": f"ACCT{idx:04d}",
            "customer_id": customer_id,
            "product_type": str(rng.choice(product_types)),
            "average_balance": round(float(rng.integers(1500, 55000)), 2),
            "utilization_rate": round(float(rng.uniform(0.15, 0.96)), 2),
            "delinquency_days": int(rng.choice([0, 0, 0, 3, 7, 15, 30, 45, 60], p=[0.34, 0.18, 0.12, 0.11, 0.08, 0.07, 0.05, 0.03, 0.02]))
        })

        for month in range(1, 13):
            year_month = f"2025-{month:02d}"
            seasonality = 1 + np.sin(month / 12 * np.pi) * 0.05
            revenue = max(120, monthly_income * rng.uniform(0.015, 0.042) * seasonality)
            service_cost = max(55, monthly_income * rng.uniform(0.005, 0.018))
            transaction_count = int(rng.integers(8, 65))
            digital_activity_score = int(rng.integers(30, 99))
            product_usage_score = int(rng.integers(20, 98))
            transaction_rows.append({
                "customer_id": customer_id,
                "year_month": year_month,
                "revenue": round(float(revenue), 2),
                "service_cost": round(float(service_cost), 2),
                "transaction_count": transaction_count,
                "digital_activity_score": digital_activity_score,
                "product_usage_score": product_usage_score
            })

    customers = pd.DataFrame(customer_rows)
    accounts = pd.DataFrame(account_rows)
    transactions = pd.DataFrame(transaction_rows)

    customers.loc[5, "monthly_income"] = np.nan
    accounts.loc[9, "utilization_rate"] = np.nan
    transactions.loc[14, "revenue"] = np.nan

    customers.to_csv(RAW_DIR / "customers.csv", index=False)
    accounts.to_csv(RAW_DIR / "accounts.csv", index=False)
    transactions.to_csv(RAW_DIR / "transactions.csv", index=False)
    print("Sample data created in data/raw")
