import os
import pandas as pd

def extract_orders(filename, data_dir="data"):
    orders_path = os.path.join(data_dir, filename)
    orders_df = pd.read_csv(orders_path)
    return orders_df

def extract_customers(filename, data_dir="data"):
    customers_path = os.path.join(data_dir, filename)
    customers_df = pd.read_csv(customers_path)
    return customers_df

def extract_products(filename, data_dir="data"):
    products_path = os.path.join(data_dir, filename)
    products_df = pd.read_csv(products_path)
    return products_df
