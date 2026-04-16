
import json
from config import DASHBOARD_DATA_DIR

def write_json(name: str, data) -> None:
    with open(DASHBOARD_DATA_DIR / name, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)

def build_dashboard_files(segment_summary, branch_summary, top_customers, risk_customers, monthly_profitability, quality_report, customer_metrics) -> None:
    summary = {
        "customer_count": int(customer_metrics["customer_id"].nunique()),
        "total_revenue": round(float(customer_metrics["annual_revenue"].sum()), 2),
        "total_profit": round(float(customer_metrics["annual_profit"].sum()), 2),
        "at_risk_count": int((customer_metrics["risk_flag"] == "At Risk").sum()),
        "high_value_count": int((customer_metrics["customer_segment"] == "High Value").sum())
    }

    write_json("summary.json", summary)
    write_json("segment_summary.json", segment_summary.to_dict(orient="records"))
    write_json("branch_summary.json", branch_summary.to_dict(orient="records"))
    write_json("top_customers.json", top_customers.to_dict(orient="records"))
    write_json("risk_customers.json", risk_customers.to_dict(orient="records"))
    write_json("monthly_profitability.json", monthly_profitability.to_dict(orient="records"))
    write_json("quality_report.json", quality_report.to_dict(orient="records"))
