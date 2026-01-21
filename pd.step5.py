# 1. select specific column
# 2. filter rows
# 3. combine multiple conditions

# 1. square brackets
# 2. boolean conditions

# selecting columns
# 1. a series
# 2. dataframe multiple columns of data

# column = df["Column Name"]
# subset = df["column1","Column2","..."]

# boolean indexing
# filtering rows based on single condition
# filtered_Rows = df[df["Salary"] > 50000]

# combine multiple conditions 
# filtered_Rows = df[(df["Column"] > value) & (df["Column2"] < 80000)]
import pandas as pd
data = {
    "Name":['Ram','Shyam','Ghanshyam','Dhoni','Chokli','Sharmaji','Abhi','Ishan'],
    "Age":[10,20,30,40,50,60,40,30],
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,79,92,88,95,80,89],
    "City":['Ratlam','Indore','Bhopal','Derkha','Motipur','Kodlipada','Pipliya','Jharipada']
}

df = pd.DataFrame(data)
# print(df)
# print(df['Name'])

subset = df[["Name","Salary"]]
# print(subset)

# filtering
fil = df[df["Salary"] > 50000]
print(fil)
filmul = df[(df['Salary'] > 50000) & (df['Age'] > 30)]
print("\n")
print(filmul)