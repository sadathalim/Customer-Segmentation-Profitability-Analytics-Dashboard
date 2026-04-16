
import pandas as pd

def clean_customers(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["monthly_income"] = cleaned["monthly_income"].fillna(cleaned["monthly_income"].median())
    cleaned["product_count"] = cleaned["product_count"].fillna(1)
    cleaned = cleaned.drop_duplicates(subset=["customer_id"])
    return cleaned

def clean_accounts(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["utilization_rate"] = cleaned["utilization_rate"].fillna(cleaned["utilization_rate"].median())
    cleaned["average_balance"] = cleaned["average_balance"].fillna(cleaned["average_balance"].median())
    cleaned = cleaned.drop_duplicates(subset=["account_id"])
    return cleaned

def clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["revenue"] = cleaned["revenue"].fillna(cleaned["revenue"].median())
    cleaned["service_cost"] = cleaned["service_cost"].fillna(cleaned["service_cost"].median())
    return cleaned

def build_quality_report(raw_customers: pd.DataFrame, raw_accounts: pd.DataFrame, raw_transactions: pd.DataFrame) -> pd.DataFrame:
    checks = [
        {
            "check_name": "Missing customer income",
            "issue_count": int(raw_customers["monthly_income"].isna().sum())
        },
        {
            "check_name": "Missing account utilization",
            "issue_count": int(raw_accounts["utilization_rate"].isna().sum())
        },
        {
            "check_name": "Missing transaction revenue",
            "issue_count": int(raw_transactions["revenue"].isna().sum())
        },
        {
            "check_name": "Duplicate customer records",
            "issue_count": int(raw_customers.duplicated(subset=["customer_id"]).sum())
        }
    ]
    report = pd.DataFrame(checks)
    report["status"] = report["issue_count"].apply(lambda count: "Passed" if count == 0 else "Resolved")
    return report
