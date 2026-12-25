import numpy as np
import pandas as pd

data = {
    "date": ["2020-01-01", "2020-07-01", "2020-08-01", "2020-03-02", "2020-01-03"],
    "name": ["Himanshu", "Robert", "Karie", "Rohan", "John"],
    "amt": [100, 200, 400, 150, 300],
}

df = pd.DataFrame(data)
print(df)
r1 = int(input("Enter the starting row position (r1): "))
r2 = int(input("Enter the ending row position (r2, exclusive): "))
df_selected = df.iloc[r1:r2]
print(df_selected)
df_new = df_selected[["name", "amt"]]
print(df_new)