import pandas as pd

# save a file:

data = {
    "Name" : ['Fareed', 'Rahul', 'Karan'],
    "Age" : [10,20,30],
    "City" : ['Halwani', 'Delhi', 'Haridwar']
}

# convert data to dataframe-- row and coulmn
save = pd.DataFrame(data)
print(save)

# save in csv file:
# save.to_csv("output.csv", index=False)

# save in excel file:
# save.to_excel("ouput.xlsx", index=False)

# save in json:
save.to_json("output.json", index=False)