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

data["freight_usd"] = pd.to_numeric(data["Freight Cost (USD)"], errors="coerce")
data["weight_kg"] = pd.to_numeric(data["Weight (Kilograms)"], errors="coerce")

print(data["freight_usd"].count())
print(data["weight_kg"].count())

order_lines = data[["ID", "ASN/DN #", "Item Description", "Line Item Quantity", "Line Item Value"]]

print(order_lines.shape)
print(order_lines["Line Item Value"].sum())

shipments = data.groupby("ASN/DN #", as_index=False).agg({
    "Country": "first",
    "Vendor": "first",
    "Fulfill Via": "first",
    "Shipment Mode": "first",
    "Delivered to Client Date": "first",
    "Scheduled Delivery Date": "max",
    "freight_usd": "first",
    "weight_kg": "first"
})

print(shipments.shape)
print(shipments["freight_usd"].count())
print(shipments["weight_kg"].count())

