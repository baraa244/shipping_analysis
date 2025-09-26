import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv('om.csv')
print(df.head())
print(df.info())
print(df.isna().sum())
print(df['ShippingCompany'].value_counts())
df['OrderDate'] = pd.to_datetime(df['OrderDate'], errors='coerce')
df['ShippedDate'] = pd.to_datetime(df['ShippedDate'], errors='coerce')
df=df.dropna(subset=['OrderDate','ShippedDate'])
df['ShippingCost']=pd.to_numeric(df['ShippingCost'],errors='coerce')
df.loc[df['ShippingCost'] < 0, 'ShippingCost'] = np.nan
df['ShippingCost'] = df['ShippingCost'].fillna(df['ShippingCost'].median())
df = df[~(df['OrderDate'].isna() & df['ShippedDate'].isna())]
print(len(df))
df['OrderID'] = df['OrderID'].fillna(method='ffill')
df['CustomerID'] = df['CustomerID'].fillna("Unknown")
df['OrderDate']=df['OrderDate'].fillna('nodate')
df['ShipCity']=df['ShipCity'].fillna('unKnown')
df['ShipCountry'] = df['ShipCountry'].str.strip().str.title()
df['ShipCity'] = df['ShipCity'].str.strip().str.title()
df['ShippingCompany'] = df['ShippingCompany'].str.strip()
df.loc[df['ShippingCompany'].str.contains("Kiwilytics", na=False), 'ShippingCompany'] = "Kiwilytics Goods Shipping LLC."
df['DeliveryDays'] = (df['ShippedDate'] - df['OrderDate']).dt.days
avg_shipping_by_company = df.groupby("ShippingCompany")['ShippingCost'].mean()
print("📊 Avg Shipping Cost by Company:")
print(avg_shipping_by_company)
df.to_csv("cleaned_orders_final.csv)",index=False)
print(df.isna().sum())