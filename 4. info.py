# ================= Summary of the data =============================
# function used: info()
# working: find out ------ no. of rows and columns
#                          column name, datatypes, non null counts, memory usage of data frame
import pandas as pd
read = pd.read_json("sample.json")
print(read.info())

read2 = pd.read_json("output.json")
print(read2.info())


