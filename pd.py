# Creater of Pandas McKinney a data scientist
import pandas as pd
# read data from CSV file
df = pd.read_csv("sales_data_sample.csv", encoding="latin1")
# df = pd.read_excel("SampleSuperstore.xlsx")
# df = pd.read_json("sample_Data.json")
print(df) 

# How to create you own data frame using Dictionary
data = {
    "Name":['Ram','Shyam','Ghanshyam','Dhoni','Chokli','Sharmaji','Abhi','Ishan'],
    "Age":[10,20,30,40,50,60,40,30],   
    "Salary":[50000,60000,45000,52000,49000,70000,48000,58000],
    "Performance Score":[85,90,79,92,88,95,80,89],
    "City":['Ratlam','Indore','Bhopal','Derkha','Motipur','Kodlipada','Pipliya','Jharipada']
}
# df = pd.DataFrame(data)
print(df)
# df.to_csv("output.csv",index=False)
# df.to_excel("output.xlsx",index=False)
df.to_json("output.json",index=False)

#Rows- head(),tail()
df = pd.read_json("sample_Data.json")
print(df.head(10))
df = pd.read_json("sample_Data.json")
print(df.tail(10))  

#Info method-
# 1. number of rows and columns
# 2. column name
# 3. int^4 float64 object
# 4. non null counts
# 5. memory usage of the data frame
df = pd.read_json("sample_Data.json")
# df = pd.read_json("output.json")
print(df.info())
print(df.describe ())

# shape and columns: 
df = pd.DataFrame(data)
print(f'Shape: {df.shape}')
print(f'Column Name: {df.columns}')
print(df)
 