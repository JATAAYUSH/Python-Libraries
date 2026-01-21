import pandas as pd

data = {
    "Name" : ['Arun','Varun','Karun','Narun','Marun'],
    "Age" : [28, 34, 22, 34, 28],
    "Salary" : [50000, 60000, 45000, 52000, 480000]
}

df = pd.DataFrame(data)
grp = df.groupby("Age")["Salary"].sum()
grp = df.groupby(["Age","Name"])["Salary"].sum()
print(grp)

# some agrigation function:
    # sum(), mean(), count(), min(), max(), std()
