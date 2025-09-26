import numpy as np
import pandas as pd
df=pd.read_csv("Customers.csv")
print(df.info())
print(df.isna().sum())
print(df.describe())
df['LastName']=df['LastName'].fillna(" ")
df['Score']=df['Score'].fillna(0)
df.groupby('Score')
print(df)
print(df.info())

