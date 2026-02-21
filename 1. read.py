import pandas as pd

# read csv file:
# read = pd.read_csv("sales_data_sample.csv", encoding= "latin1")

# read excel file:
read = pd.read_excel("academic_records.xlsx")

# read json file:
# read = pd.read_json("sample_Data.json")
print(read)

# gcsfs library can be used to read file stored in cloud

# ths comment is to check github status only
