from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
root=Path(__file__).resolve().parents[1]
out=root/"outputs"
out.mkdir(exist_ok=True)
df=pd.read_csv(root/"data/raw_sales.csv")
print("Raw rows:",len(df))
df=df.drop_duplicates().copy()
df["date"]=pd.to_datetime(df["date"],errors="coerce")
df["sales"]=pd.to_numeric(df["sales"],errors="coerce")
df["sales"]=df["sales"].fillna(df["sales"].median())
df=df.dropna(subset=["date"])
df.to_csv(out/"cleaned_sales.csv",index=False)
print(df.describe(include="all"))
print(df.isna().sum())
print("Regional sales:\n",df.groupby("region")["sales"].sum())
sns.set_theme()
fig,axes=plt.subplots(2,2,figsize=(12,8))
sns.lineplot(data=df,x="date",y="sales",ax=axes[0,0])
sns.histplot(data=df,x="sales",ax=axes[0,1])
sns.boxplot(data=df,x="region",y="sales",ax=axes[1,0])
sns.scatterplot(data=df,x="units",y="sales",hue="product",ax=axes[1,1])
fig.tight_layout()
fig.savefig(out/"eda_charts.png",dpi=150)
