# ================ Preview Data ================================
#head(n)  --- display start  rows of data
# tail(n) --- display last  rows of data
# n --- no. of rows to display

import pandas as pd
read = pd.read_csv("sales_data_sample.csv", encoding="latin1")
print("Display first 10 rows")
print(read.head(10))

print("Display last 10 rows")
print(read.tail(10))



