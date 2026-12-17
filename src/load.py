import pandas as pd
data = pd.read_csv("data/SCMS_Delivery_History_Dataset.csv")
print(data.shape)

unique_part = data["ASN/DN #"].nunique()
print(unique_part)

ltotal = data["Line Item Value"].sum()
print(ltotal)