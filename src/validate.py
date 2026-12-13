import transform
import pandas as pd
# Goal: Split Good and bad data into separate files for review

def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    # Check for missing values in the following columns: vendor_item_code, uom, cost
    missing_vendor_item_code = df[df['vendor_item_code'].isnull()]
    missing_uom = df[df['uom'].isnull()]
    missing_cost = df[df['cost'].isnull()]

    # Save the rows with missing values to separate Excel files for review
    missing_vendor_item_code.to_excel('../data/output/REVIEW_missing_vendor_item_code.xlsx', index=False)
    missing_uom.to_excel('../data/output/REVIEW_missing_uom.xlsx', index=False)
    missing_cost.to_excel('../data/output/REVIEW_missing_cost.xlsx', index=False)

    return df

if __name__ == "__main__":
    df = transform.transform_data()
    df = validate_data(df)
