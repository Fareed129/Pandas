# 1- how big is your dataset
# 2- what are the names of columns

import pandas as pd

# step 1: sample data frame using dictonary:
data = {
    "name": ['fareed', 'rahul', 'shyam', 'jagdish', 'kavya', 'raj', 'simran'],
    "age" : [10,20,30,40,50, 60 , 30],
    "salary": [50000, 3000, 2000, 5000, 60000, 30000, 2000],
    "performance score": [50, 60, 30, 50, 20, 40, 60]
}
df = pd.DataFrame(data)
print(df)

# find shape:
print(f"shape: {df.shape} ")
# find columns:
print(f"columns: {df.columns} ")

