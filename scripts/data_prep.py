import pandas as pd
df = pd.read_csv('data/online_retail_clean.csv', parse_dates=['InvoiceDate'])
# Basic preprocessing example
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
df.to_csv('data/online_retail_processed.csv', index=False)
print('Saved processed CSV to data/online_retail_processed.csv')