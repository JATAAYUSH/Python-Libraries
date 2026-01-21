import pandas as pd

df_cus = pd.DataFrame({
    "Customer_Id":[1, 2, 3],
    "Name":['Ramesh','Suresh','Kalpesh']
})

df_order = pd.DataFrame({
    "Customer_Id":[1, 2, 4],
    "OrderAmount":[250, 340, 130]
})

df_merge = pd.merge(df_cus, df_order, on="Customer_Id", how="left")
print(df_merge)