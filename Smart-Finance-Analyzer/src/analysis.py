def monthly_spending(df):
    return df.groupby(df['Date'].dt.month)['Amount'].sum()

def category_spending(df):
    return df.groupby('Category')['Amount'].sum()
