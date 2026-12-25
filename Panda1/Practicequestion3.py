import numpy as np
import pandas as pd

data = {
    "name": ["Sam", "Roma", "Mark"],
    "profession": ["dev", "mle", "Data scientist"],
    "gender": ["male", "female", "male"],
    "age": [21, 20, 25],
    "review": ["No comments", "hardworker", "need improvement"],
    "rating": [10, 5, 7],
}

df = pd.DataFrame(data)
print(df)
new_df = df.loc[df["rating"] >= 6, ["profession", "gender", "age"]]
print(new_df)