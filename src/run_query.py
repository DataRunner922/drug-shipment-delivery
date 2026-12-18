import duckdb

con=duckdb.connect("data/shipments.duckdb")
with open('sql/q1_late_by_year.sql') as f:
    read_data = f.read()
print(con.sql(read_data))
con.close()
