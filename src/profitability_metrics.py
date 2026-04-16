
import pandas as pd

def build_segment_summary(customer_metrics: pd.DataFrame) -> pd.DataFrame:
    summary = customer_metrics.groupby("customer_segment", as_index=False).agg(
        customer_count=("customer_id", "count"),
        total_revenue=("annual_revenue", "sum"),
        total_cost=("annual_cost", "sum"),
        total_profit=("annual_profit", "sum"),
        avg_profit_margin=("profit_margin_pct", "mean")
    )
    summary = summary.sort_values(by="total_profit", ascending=False)
    return summary

def build_branch_summary(customer_metrics: pd.DataFrame) -> pd.DataFrame:
    summary = customer_metrics.groupby("branch", as_index=False).agg(
        customer_count=("customer_id", "count"),
        total_revenue=("annual_revenue", "sum"),
        total_profit=("annual_profit", "sum"),
        avg_balance=("average_balance", "mean"),
        at_risk_count=("risk_flag", lambda values: int((values == "At Risk").sum()))
    )
    summary = summary.sort_values(by="total_profit", ascending=False)
    return summary

def build_top_customers(customer_metrics: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    columns = [
        "customer_id", "customer_name", "branch", "customer_segment", "annual_revenue",
        "annual_cost", "annual_profit", "profit_margin_pct", "average_balance"
    ]
    return customer_metrics.sort_values(by="annual_profit", ascending=False)[columns].head(top_n)

def build_risk_customers(customer_metrics: pd.DataFrame, top_n: int = 15) -> pd.DataFrame:
    columns = [
        "customer_id", "customer_name", "branch", "customer_segment", "risk_flag",
        "credit_score", "utilization_rate", "delinquency_days", "annual_profit"
    ]
    filtered = customer_metrics[customer_metrics["risk_flag"] == "At Risk"]
    return filtered.sort_values(by=["delinquency_days", "utilization_rate"], ascending=[False, False])[columns].head(top_n)

def build_monthly_profitability(transactions: pd.DataFrame) -> pd.DataFrame:
    monthly = transactions.groupby("year_month", as_index=False).agg(
        total_revenue=("revenue", "sum"),
        total_cost=("service_cost", "sum")
    )
    monthly["total_profit"] = monthly["total_revenue"] - monthly["total_cost"]
    return monthly.sort_values(by="year_month")
