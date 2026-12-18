    # drug-shipment-delivery
    ## The Question
    This is a personal project using public data to work through a real world supply chain scenario. 

    The request: A supply chain director at a global health program wants to know which vendors and routes deliver late, what freight is costing, and what to fix first.

    To answer these questions I am cleaning the data, loading data frames into duckdb, answering quetions using SQL, and making a recommendation. 


    Findings in progress. 
    ## Data
    This is real delivery history for HIV medications and test kits that a US aid program sent to 43 countries. I am using the Kaggle link [Supply Chain Shipment Pricing Data](https://www.kaggle.com/datasets/divyeshardeshana/supply-chain-shipment-pricing-data) as the original data source is no longer available. This is from 2006 to 2015; due to past data this does not represent any vendor today. Each row represents one item on an order so the file has 10,324 rows but only 7,030 shipments. The publisher mentions data is not meant to show lead time or full cost for single order line. 

    ## Problems I found with data
    - All five date colums are stored as text
    - PO Sent to Vendor Date and PQ First Sent to Client Date has non dates in it, did not change since not using data
    - Dates are written in two different styles
    - Freight included in the price: blank, because we don't know the amount.
    - Billed separately: blank, for the same reason.
    - Notes pointing to another row: blank, so the same bill isn't counted twice.

## Findings

**Question 1: late shipments by year** (`sql/q1_late_by_year.sql`)

Warehouse shipments (From RDC) and direct shipments (Direct Drop) had similar late rates through 2009, and both rose in 2010. Direct shipments were slightly higher in 2010 and 2011, then fell, to 9.4% in 2013 and under 4% in 2014 and 2015. Warehouse shipments stayed much higher, at 26.6% to 37.5% late in 2011 and from 2013 to 2015. 2012 was an exception, when warehouse shipments dropped to 7.9% late.


