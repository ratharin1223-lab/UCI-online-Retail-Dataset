import pandas as pd
from sklearn.cluster import KMeans
df = pd.read_csv('data/online_retail_processed.csv', parse_dates=['InvoiceDate'])
# Placeholder ML pipeline example: simple RFM clustering
snapshot_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (snapshot_date - x.max()).days,
    'InvoiceNo': 'nunique',
    'TotalPrice': 'sum'
})
rfm.columns = ['recency','frequency','monetary']
rfm = rfm[rfm['monetary']>0]
kmeans = KMeans(n_clusters=4, random_state=42).fit(rfm[['recency','frequency','monetary']])
rfm['cluster'] = kmeans.labels_
rfm.to_csv('outputs/rfm_clustered.csv')
print('RFM clustering saved to outputs/rfm_clustered.csv')