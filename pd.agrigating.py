import pandas as pd

data = {
    "Name":['Ram',None,'Ghanshyam','Dhoni','Chokli','Sharmaji','Abhi','Ishan'],
    "Age":[10,None,30,40,50,60,40,None],   
    "Salary":[50000,None,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,None,79,92,88,None,80,89],
    "City":['Ratlam',None,'Bhopal','Derkha','Motipur','Kodlipada','Pipliya','Jharipada']
}

df = pd.DataFrame(data)

print("MEAN",df["Age"].mean())
print("SUM",df["Age"].sum())
print("MIN",df["Age"].min())
print("MAX",df["Age"].max())