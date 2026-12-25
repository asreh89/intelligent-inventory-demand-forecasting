"""
Generate a lightweight retail summary for dashboard deployment.

Author: Mohammed Asrih
"""

import json
import pandas as pd

from pathlib import Path


# Define project paths
ROOT_PATH = Path(__file__).resolve().parents[1]

PROCESSED_PATH = ROOT_PATH / "data" / "processed"


# Load only required columns
retail_data = pd.read_parquet(
    PROCESSED_PATH / "cleaned_retail.parquet",
    columns=[
        "StockCode",
        "Quantity",
        "UnitPrice"
    ]
)


# Calculate business summary
retail_summary = {
    "total_transactions": int(len(retail_data)),

    "total_products": int(
        retail_data["StockCode"].nunique()
    ),

    "total_units_sold": int(
        retail_data["Quantity"].sum()
    ),

    "gross_sales_revenue": round(
        float(
            (
                retail_data["Quantity"]
                * retail_data["UnitPrice"]
            ).sum()
        ),
        2
    )
}


# Export summary
output_path = PROCESSED_PATH / "retail_summary.json"

with open(output_path, "w", encoding="utf-8") as file:

    json.dump(
        retail_summary,
        file,
        indent=4
    )


print("Retail summary exported successfully.")

print(json.dumps(retail_summary, indent=4))