import pandas as pd

data = {
    "Name":['Ram','Shyam','Ghanshyam','Dhoni','Chokli','Sharmaji','Abhi','Ishan'],
    "Age":[10,20,30,40,50,60,40,30],   
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,79,92,88,95,80,89],
    "City":['Ratlam','Indore','Bhopal','Derkha','Motipur','Kodlipada','Pipliya','Jharipada']
}

df = pd.DataFrame(data)
print(df)  

# .loc[] - for update.
df.loc[1,'Salary'] = 55000
print(df)

# incrementing salary
df['Salary'] = df['Salary'] * 1.05
print(df)

# drop method - removing  stater ki reel and koyal
df.drop(columns=["Performan  ce Score"], inplace = True) #single column
df.drop(columns=["Performance Score","Age"], inplace = True) #multiple column
print(df)