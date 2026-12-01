from src.extract import (
    extract_orders,
    extract_customers,
    extract_products
)

from src.validation import generate_quality_report

from src.transform import (
    clean_orders,
    clean_customers,
    clean_products,
    merge_datasets,
    calculate_revenue
)

from src.analysis import (
    overall_analysis,
    monthly_analysis,
    city_analysis,
    product_analysis,
    customer_analysis
)

from src.load import save_all_reports