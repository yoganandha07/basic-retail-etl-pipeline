import pandas as pd 


def check_duplicates(df: pd.DataFrame, column: str):
    dup_count = df[column].duplicated().sum()
    return dup_count

def check_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    missing_df = pd.DataFrame({
        "column_name": df.columns,
        "missing_count": df.isnull().sum().values
    })
    return missing_df

def generate_quality_report(orders_df):
    quality_report = pd.DataFrame({
        "Metric": ["TotalRows", "DuplicateOrderIDs", "MissingQuantity", "MissingOrderDate", "MissingCustomerID"],
        "Result": [
            len(orders_df),
            orders_df["OrderID"].duplicated().sum(),
            orders_df["Quantity"].isna().sum(),
            orders_df["OrderDate"].isna().sum(),
            orders_df["CustomerID"].isna().sum()
        ]
    })
    return quality_report