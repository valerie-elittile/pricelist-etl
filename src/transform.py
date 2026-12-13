import extract
import pandas as pd
# Goal: Clean, filter, and restructure/standardize the data

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    columns = df.columns

    # Clean columns names: strip whitespace, lowercase, replace spaces with underscores
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
    df = df.rename(columns={'pieces_per_box': 'pcs/bx', 'sq_ft_per_box': 'sf/bx', 'sq_ft_per_each': 'sf/pc'})

    '''
    Column: 
        Series - Clean up series names by stripping whitespace and converting to title case
        Product Name - Clean up product names by stripping whitespace and converting to title case, uppercase X in sizes
        Vendor Item Code - Ensure that the vendor item code is a string with 6 characters, padding with leading zeros if necessary
        UOM - Ensure that the unit of measure is in uppercase
        Size - Clean up size names with "12X12" format inches, stripping whitespace, and converting to uppercase
        Color - Clean up color names by stripping whitespace and converting to title case
        Finish - Clean up finish names by stripping whitespace and converting to title case
        pcs/bx - Ensure that the pieces per box is an integer


    '''
   
    df['series'] = df['series'].str.strip().str.title()
    df['product_name'] = df['product_name'].str.strip().str.title()
    df['product_name'] = df['product_name'].str.replace(r'\b(x)\b', r'\1', regex=True)
    df['vendor_item_code'] = df['vendor_item_code'].astype(str).str.zfill(6)
    df['uom'] = df['uom'].str.strip().str.upper()
    df['uom'] = df['uom'].replace({'SQFT': 'SF', 'EACH': 'PC', 'BOX':'BX'})
    df['size'] = df['size'].str.strip().str.upper()
    df['size'] = df['size'].str.replace(r'(\d+)\s*[xX]\s*(\d+)', r'\1X\2', regex=True)
    df['color'] = df['color'].str.strip().str.title()
    df['finish'] = df['finish'].str.strip().str.title()

    # Ensure that the pieces per box is an integer
    df['pcs/bx'] = pd.to_numeric(df['pcs/bx'], errors='coerce').astype('Int64')
    

    return df

if __name__ == "__main__":
    df = extract.raw_data()
    transformed_df = transform_data(df)
    print(transformed_df.head())
    print(transformed_df.info())