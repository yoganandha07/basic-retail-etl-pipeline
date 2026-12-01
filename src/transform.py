import pandas as pd 


def clean_orders(orders_df: pd.DataFrame):
    orders_df = orders_df.drop_duplicates(subset=["OrderID"], keep="first")
    orders_df["Quantity"] = orders_df["Quantity"].fillna(orders_df["Quantity"].median())
    orders_df["OrderDate"] = pd.to_datetime(orders_df["OrderDate"], format="%Y-%m-%d")
    return orders_df

def clean_customers(customers_df: pd.DataFrame):
    customers_df["City"] = customers_df["City"].fillna("Unknown")
    return customers_df

def clean_products(products_df: pd.DataFrame):
    products_df["UnitPrice"] = products_df["UnitPrice"].fillna(
        products_df.groupby("Category")["UnitPrice"].transform("median")
    )
    return products_df

def merge_datasets(orders, customers, products):
    retail_data = orders.merge(customers, how="left", on="CustomerID").merge(products, how="left", on="ProductID")
    return retail_data

def calculate_revenue(df):
    df = df.copy()
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    return df