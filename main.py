from src import (
    extract_customers,
    extract_orders,
    extract_products,
    generate_quality_report,
    clean_orders,
    clean_customers,
    clean_products,
    merge_datasets,
    calculate_revenue,
    overall_analysis,
    monthly_analysis,
    city_analysis,
    product_analysis,
    customer_analysis,
    save_all_reports
)

def main():
    #extract data
    orders = extract_orders("orders.csv")
    customers = extract_customers("customers.csv")
    products = extract_products("products.csv")
    
    #Validate Data
    quality_report = generate_quality_report(orders)
    #print(quality_report)
    
    #Clean Data
    df_clean_orders = clean_orders(orders)
    df_clean_customers = clean_customers(customers)
    df_clean_products = clean_products(products)
    after_cleaning_quality_report = generate_quality_report(df_clean_orders)
    retail_data = merge_datasets(df_clean_orders, df_clean_customers, df_clean_products)
    retail_data = calculate_revenue(retail_data)
    
    #Analyze data
    overall_report = overall_analysis(retail_data)
    monthly_report = monthly_analysis(retail_data)
    city_report = city_analysis(retail_data)
    product_report = product_analysis(retail_data)
    customer_report = customer_analysis(retail_data)
    
    #save reports
    reports = {
        "quality_report": quality_report,
        "cleaned_quality_report": after_cleaning_quality_report,
        "overall_report": overall_report,
        "monthly_report": monthly_report,
        "city_report": city_report,
        "product_report": product_report,
        "customer_report": customer_report
    }
    save_all_reports(reports)

if __name__ == "__main__":
    main()
    