import pandas as pd

df_r1 = pd.DataFrame({
    "ID":[1, 2, 3],
    "Name":["Ram", "Shyam", "Kam"]
})

df_r2 = pd.DataFrame({
    "ID":[4, 5, 6],
    "Name":["Rama", "Shyama", "Kama"]
})

# verticaly 
concatinate = pd.concat([df_r1, df_r2], axis=0, ignore_index = True)
# horizontaly
concatinate = pd.concat([df_r1, df_r2], axis=1, ignore_index = False)

print(concatinate)