import pandas as pd

def load_data():
    # Auto-detect separator
    df = pd.read_csv('data/transactions.csv', sep=None, engine='python')

    # Clean column names
    df.columns = df.columns.str.strip()

    # Clean Amount column (remove symbols like ₹, commas, letters)
    df['Amount'] = df['Amount'].astype(str).str.replace(r'[^0-9.-]', '', regex=True)

    # Convert to float safely
    df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')

    # Convert Date safely
    df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

    # Remove invalid rows
    df = df.dropna()

    return df
