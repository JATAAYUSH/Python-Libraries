import pandas as pd

data = {
    "Name":['Ram',None,'Ghanshyam','Dhoni','Chokli','Sharmaji','Abhi','Ishan'],
    "Age":[10,None,30,40,50,60,40,None],   
    "Salary":[50000,None,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,None,79,92,88,None,80,89],
    "City":['Ratlam',None,'Bhopal','Derkha','Motipur','Kodlipada','Pipliya','Jharipada']
}

df = pd.DataFrame(data)
print(df)  

# print(df.isnull().sum())

# # dropna() 
# print(" remove none values")
# df.dropna(axis = 0,inplace=True)
# print(df)

# # fillna
# print("fill none value")
# df.fillna(0,inplace = True)
# print(df)

# print("fill at perticular column")
# df['Age'].fillna(df['Age'].mean(), inplace = True) 
# df['Salary'].fillna(df['Salary'].mean(),inplace = True)
# print(df)

# interpolate method -linear(), polynomial(), time()
# 1. preserve data integrity
# 2. smooth trends 
# 3. avoid data loss

data = {
    "Time":[1,2,3,4,5],
    "Value":[10, None, 30, None, 50]
}

df = pd.DataFrame(data)
print("Before interpoltion")
print(df)

df['Value'] = df['Value'].interpolate(method = "linear")
print("After interpoltion")
print(df)

# where to use
    # timer series data
    # numerical data with trends
    # avoid dropping rows
