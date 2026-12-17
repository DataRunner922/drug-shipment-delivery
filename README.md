# drug-shipment-delivery
## Problems I found with data
- All five date colums are stored as text
- PO Sent to Vendor Date and PQ First Sent to Client Date has non dates in it, did not change since not using data
- Dates are written in two different style
-Freight included in the price: blank, because we don't know the amount.
-Billed separately: blank, for the same reason.
-Notes pointing to another row: blank, so the same bill isn't counted twice.
