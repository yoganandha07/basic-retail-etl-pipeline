import pandas as pd

def overall_analysis(df: pd.DataFrame):
    df = df.loc[df["Status"] == "Completed"]
    overall_report = pd.DataFrame({
    "TotalOrders": [len(df)],
    "TotalQuantity": [df["Quantity"].sum()],
    "TotalRevenue": [df["Revenue"].sum()]
    })
    return overall_report

def monthly_analysis(df: pd.DataFrame):
    monthly_report = (
        df.loc[df["Status"] == "Completed"]
        .groupby(df["OrderDate"].dt.to_period("M")).agg(
            TotalOrders = ("OrderID", "count"),
            QuantitySold = ("Quantity", "sum"),
            Revenue = ("Revenue", "sum")
        ).reset_index()
    )
    return monthly_report

def city_analysis(df: pd.DataFrame):
    city_report = (
        df.loc[df["Status"] == "Completed"]
        .groupby("City").agg(
            TotalOrders = ("OrderID", "count"),
            TotalRevenue = ("Revenue", "sum")
        ).reset_index().sort_values(by="TotalRevenue", ascending=False)
    )
    return city_report

def product_analysis(df: pd.DataFrame):
    product_report = (
        df.loc[df["Status"] == "Completed"]
        .groupby("ProductName").agg(
            QuantitySold = ("Quantity", "sum"),
            TotalRevenue = ("Revenue", "sum"),
            AvgUnitPrice = ("UnitPrice", "mean")
        ).reset_index().sort_values(by="TotalRevenue", ascending=False)
    )
    return product_report

def customer_analysis(df: pd.DataFrame):
    customer_report = (
        df.loc[df["Status"] == "Completed"]
        .groupby(["CustomerName", "City"]).agg(
            TotalOrders = ("OrderID", "count"),
            TotalQuantity = ("Quantity", "sum"),
            TotalSpending = ("Revenue", "sum")
        ).reset_index().sort_values(by="TotalSpending", ascending=False)
    )
    return customer_report