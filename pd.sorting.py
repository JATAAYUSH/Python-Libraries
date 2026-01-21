# df.sort_values(by = "Column Name", ascending = True/False,inplace = True)
import pandas as pd

data = {
    "Name" : ['Arun','Karun','Varun','Tarun'],
    "Age" : [27, 37, 27,19],
    "Salary" : [20000, 30000, 35000, 25000]
}

df = pd.DataFrame(data)
print(df)

print("Sorting Age in Descending order")
df.sort_values(by=["Age","Salary"], ascending = [True,False], inplace=True)
print(df)