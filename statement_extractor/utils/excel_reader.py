import pandas as pd

def extract_excel_data(filepath):
    df = pd.read_excel(filepath) if filepath.endswith('xlsx') else pd.read_csv(filepath)
    return df.to_dict(orient='records')
