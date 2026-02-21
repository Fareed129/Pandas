import pandas as pd

# step 1: sample data frame using dictonary:
data = {
    "name": ['fareed', 'rahul', 'shyam', 'jagdish', 'kavya', 'raj', 'simran'],
    "age" : [10,20,30,40,50, 60 , 30],
    "salary": [50000, 3000, 2000, 5000, 60000, 30000, 2000],
    "performance score": [50, 60, 30, 50, 20, 40, 60]
}
sample_data = pd.DataFrame(data)
print(sample_data)

print('descriptive statistics')
print(sample_data.describe())