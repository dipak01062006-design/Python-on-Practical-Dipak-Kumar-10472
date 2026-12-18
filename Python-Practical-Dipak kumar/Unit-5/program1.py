import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1, 14),
    "Region": ["East","West","North","East","West","North","East","West","North","East","West","North","East"],
    "Category": ["A","B","A","B","A","B","A","B","A","B","A","B","A"],
    "Units_Sold": [2,3,np.nan,4,5,2,3,4,5,2,3,4,2],
    "Unit_Price": [100,200,150,100,200,150,100,200,150,100,200,150,100]
}

df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[:2]], ignore_index=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())

# Calculate sales
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# loc and iloc
print(df.loc[df["Region"] == "East"])
print(df.iloc[:5])

# Group summary
print(df.groupby("Region")["Total_Sales"].agg(["sum","mean","count"]))
print(df.groupby("Category")["Total_Sales"].agg(["sum","mean","count"]))

# Statistics
print(df.describe())
