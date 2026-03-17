def sales_summary(df):
    return df.groupby('Region')['Sales'].sum()

def profit_summary(df):
    return df.groupby('Product')['Profit'].sum()