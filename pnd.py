import pandas as pd
import numpy as np
company=pd.Series(["ali","khaled","baraa",np.nan],name="revenue")
df=pd.DataFrame({
    "CLUB":["liverbool","MANCITY","MANUNITED","CHELSEA"],
    "PLAYER":["SALAH","HALAND","BRUNO","PALMER"],
    "GOALS":[22,25,18,15]
})
print("data frame ex","\n", df)
print(company)
print(df.info)
print(df.isna())
print(df.isna().sum())
print(df.describe())
df.loc[1,'GOALS']=26
print(df,"\n")
print(df.dropna())
print(df.info)
x=df.groupby('GOALS')['PLAYER'].sum()
print(x)
