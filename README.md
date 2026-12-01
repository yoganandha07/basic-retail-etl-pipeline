# Retail ETL Data Engineering Project

### Python | Pandas | ETL | Data Quality

<div align="center">

![ETL Pipeline](etl_pipeline.png)

</div>

## 1. Project Overview

This project demonstrates a basic end-to-end ETL (Extract, Transform, Load) pipeline using Python and Pandas.

The pipeline processes retail data from CSV files, performs data quality checks, cleans and transforms the data, generates business analysis reports, and exports the results into CSV files.

The main objective is to understand the fundamentals of building a structured ETL pipeline and working with real-world data processing tasks.

## 2. ETL Pipeline

The project follows these stages:

1. **Extract** – Read retail data from CSV files.
2. **Validate** – Check data quality, including duplicate records and missing values.
3. **Transform** – Clean data, handle missing values, merge datasets, and calculate revenue.
4. **Analyze** – Generate business reports using Pandas.
5. **Load** – Export the generated reports into CSV files.

## 3. Project Structure

```text
retail-etl-project/
│
├── data/
│   ├── orders.csv
│   ├── customers.csv
│   └── products.csv
│
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── validation.py
│   ├── transform.py
│   ├── analysis.py
│   └── load.py
│
├── output/
│
├── main.py
├── requirements.txt
├── README.md
└── etl_pipeline.png
```

## 4. Technologies Used

- **Python** – Main programming language.
- **Pandas** – Data manipulation, cleaning, merging, and analysis.
- **OS Module** – File and directory management.
- **CSV** – Source data and output report format.

## 5. Pipeline Implementation

### Extract

The extraction module reads three CSV datasets:

- Orders
- Customers
- Products

Each dataset is loaded into a Pandas DataFrame for further processing.

### Validate

The validation module checks incoming data quality.

Implemented checks:

- Total number of records.
- Duplicate Order IDs.
- Missing Quantity.
- Missing Order Date.
- Missing Customer ID.

A quality report is generated before cleaning to understand the original data quality.

### Transform

The transformation module performs the following operations:

**Orders**

- Remove duplicate Order IDs.
- Handle missing Quantity using the median.
- Convert OrderDate into datetime format.

**Customers**

- Handle missing City values by replacing them with `Unknown`.

**Products**

- Handle missing UnitPrice values using the median UnitPrice within each Category.

**Dataset Integration**

- Merge Orders with Customers using CustomerID.
- Merge the result with Products using ProductID.
- Calculate Revenue using Quantity × UnitPrice.

### Data Quality After Cleaning

After cleaning the orders dataset, another quality report is generated.

This helps compare the data quality before and after the cleaning process.

Two reports are maintained:

- `quality_report.csv` – Original data quality.
- `cleaned_quality_report.csv` – Data quality after cleaning.

### Analyze

The analysis module generates five business reports using completed orders.

| Report            | Description                                                 |
| ----------------- | ----------------------------------------------------------- |
| Overall Analysis  | Total orders, quantity, and revenue                         |
| Monthly Analysis  | Monthly orders, quantity sold, and revenue                  |
| City Analysis     | Orders and revenue by city                                  |
| Product Analysis  | Product-wise quantity sold, revenue, and average unit price |
| Customer Analysis | Customer-wise orders, quantity, and total spending          |

### Load

The loading module exports all generated reports into the `output/` directory.

The output directory is automatically created if it does not exist.

## 6. Output Reports

After successful execution, the following CSV files are generated:

```text
output/
│
├── quality_report.csv
├── cleaned_quality_report.csv
├── overall_report.csv
├── monthly_report.csv
├── city_report.csv
├── product_report.csv
└── customer_report.csv
```

## 7. How to Run the Project

### Prerequisites

- Python 3.x
- pip

### Step 1: Clone the Repository

```bash
git clone https://github.com/yoganandha07/basic-retail-etl-pipeline.git
```

### Step 2: Navigate to the Project Directory

```bash
cd basic-retail-etl-pipeline
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Add Input Data

Place the following CSV files inside the `data/` directory:

- orders.csv
- customers.csv
- products.csv

### Step 6: Execute the Pipeline

```bash
python main.py
```

### Step 7: Check Generated Reports

Once execution is complete, check the `output/` directory for the generated CSV reports.

## 8. Key Learning Outcomes

Through this project, I practiced:

- Building a modular Python application.
- Working with Pandas DataFrames.
- Extracting data from multiple CSV files.
- Identifying duplicate and missing records.
- Performing data cleaning and transformation.
- Merging multiple datasets.
- Performing aggregations and business analysis.
- Generating data quality reports before and after cleaning.
- Exporting processed data into CSV files.
- Understanding the basic ETL architecture.

## 9. Future Scope

This project focuses on fundamental ETL concepts. Possible future enhancements include:

- Implement logging and exception handling.
- Introduce configuration management.
- Load transformed data into a relational database.
- Automate pipeline execution.
- Implement advanced data quality checks.
- Build scalable pipelines using Apache Spark.

## 10. Conclusion

This project was built as a practical introduction to Data Engineering and ETL fundamentals.

It demonstrates how raw retail data can be extracted, validated, transformed, analyzed, and converted into structured reports for business consumption.

**Project Status:** Completed – Basic ETL Pipeline
