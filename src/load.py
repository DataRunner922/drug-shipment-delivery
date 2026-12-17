import pandas as pd
data = pd.read_csv("data/SCMS_Delivery_History_Dataset.csv")
print(data.shape)

unique_part = data["ASN/DN #"].nunique()
print(unique_part)

ltotal = data["Line Item Value"].sum()
print(ltotal)

data["Scheduled Delivery Date"] = pd.to_datetime(data["Scheduled Delivery Date"], format="%d-%b-%y")
data["Delivered to Client Date"] = pd.to_datetime(data["Delivered to Client Date"], format="%d-%b-%y")
data["Delivery Recorded Date"] = pd.to_datetime(data["Delivery Recorded Date"], format="%d-%b-%y")

print(data["Scheduled Delivery Date"].dtypes)
print(data["Delivered to Client Date"].dtypes)
print(data["Delivery Recorded Date"].dtypes)