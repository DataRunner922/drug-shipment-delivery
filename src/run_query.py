import duckdb

con=duckdb.connect("data/shipments.duckdb")
with open('sql/q2_late_by_vendor.sql') as f:
    read_data = f.read()
print(con.sql(read_data))
con.close()
