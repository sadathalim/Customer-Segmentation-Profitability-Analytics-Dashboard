
import pandas as pd
import numpy as np

def assign_customer_segment(row: pd.Series) -> str:
    if row["annual_profit"] >= 9500 and row["average_balance"] >= 18000 and row["digital_activity_score"] >= 65:
        return "High Value"
    if row["annual_profit"] >= 5000 and row["average_balance"] >= 9000:
        return "Growth"
    if row["segment_hint"] == "Small Business":
        return "Business Managed"
    return "Core"

def build_customer_metrics(customers: pd.DataFrame, accounts: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame:
    monthly = transactions.groupby("customer_id", as_index=False).agg(
        annual_revenue=("revenue", "sum"),
        annual_cost=("service_cost", "sum"),
        avg_transaction_count=("transaction_count", "mean"),
        digital_activity_score=("digital_activity_score", "mean"),
        product_usage_score=("product_usage_score", "mean")
    )

    merged = customers.merge(accounts, on="customer_id", how="left").merge(monthly, on="customer_id", how="left")
    merged["annual_profit"] = merged["annual_revenue"] - merged["annual_cost"]
    merged["profit_margin_pct"] = np.where(
        merged["annual_revenue"] > 0,
        (merged["annual_profit"] / merged["annual_revenue"]) * 100,
        0
    )
    merged["risk_flag"] = np.where(
        (merged["utilization_rate"] >= 0.80) | (merged["delinquency_days"] >= 30) | (merged["credit_score"] <= 620),
        "At Risk",
        "Stable"
    )
    merged["customer_segment"] = merged.apply(assign_customer_segment, axis=1)
    return merged
