import pandas as pd
import os
import numpy as np
# Goal: Pull raw data from excel price list file

dir_path = os.path.dirname(os.path.realpath(__file__))

def raw_data() -> pd.DataFrame:
    df = pd.read_excel(os.path.join(dir_path, "..", "data", "input", "messy_vendor_price_list.xlsx"),sheet_name="Price List", dtype={'Vendor Item Code': str
                                                                                                    })
    return df
