import os
import pandas as pd

def save_report(df: pd.DataFrame, filename: str, output_dir: str = "output"):
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, f"{filename}.csv")
    df.to_csv(file_path, index=False)
    print(f"Saved: {file_path}")

def save_all_reports(reports: dict[str, pd.DataFrame], output_dir: str = "output"):
    for filename, df in reports.items():
        save_report(df, filename, output_dir)

        
