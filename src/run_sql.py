import sys 
import duckdb 

with open(sys.argv[1]) as f:
    query=f.read()

print(duckdb.sql(query))