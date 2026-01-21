import pandas as pd

# Reading CSV file:
df = pd.read_csv("netflix_titles.csv", encoding="latin1")
print(df)
print("File not found.")
