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

# adding column
df["Bonus"] = df["Salary"]*0.1
print(df)

# inserting values
df.insert(0,"Employ Id",[10,20,30,40,50,60,70,80])
print(df)