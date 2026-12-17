import pandas as pd
data = pd.read_csv("data/SCMS_Delivery_History_Dataset.csv")
# print(data.dtypes)

"""
print(data["PQ First Sent to Client Date"].value_counts())
print(data["PO Sent to Vendor Date"].value_counts())
print(data["Scheduled Delivery Date"].value_counts()) 
print(data["Delivered to Client Date"].value_counts())
print(data["Delivery Recorded Date"].value_counts())


data["Scheduled Delivery Date"] = pd.to_datetime(data["Scheduled Delivery Date"], format="%d-%b-%y")
data["Delivered to Client Date"] = pd.to_datetime(data["Delivered to Client Date"], format="%d-%b-%y")

print(data["Scheduled Delivery Date"].dtypes)
print(data["Delivered to Client Date"].dtypes)

"""
#print(data["Freight Cost (USD)"].unique())
#print(data["Weight (Kilograms)"].unique())

print(data["Freight Cost (USD)"].str.startswith("See").sum())
print(data["Weight (Kilograms)"].str.startswith("See").sum())

print(data["Freight Cost (USD)"].value_counts())
print(data["Weight (Kilograms)"].value_counts())