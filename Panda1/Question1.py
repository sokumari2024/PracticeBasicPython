import numpy as np
import pandas as pd

from pathlib import Path
from urllib.request import urlopen

url = "https://drive.google.com/uc?export=download&id=1E3bwvYGf1ig32RmcYiWc0IXPN-mD_bI_"
with urlopen(url, timeout=30) as response:
    content = response.read()

if content.lstrip().lower().startswith((b"<!doctype html", b"<html")):
    raise ValueError(
        "Google Drive returned a web page instead of the CSV. "
        "Check that the file is accessible to anyone with the link."
    )

output_path = Path(__file__).resolve().parent / "mckinsey.csv"
output_path.write_bytes(content)
print(f"Downloaded CSV to: {output_path}")

df = pd.read_csv(output_path)
print(df.head())
print(type(df))
print(df.shape)
Country= df['country']
print(Country)
print(type(Country))
print(df.info())
print(df.tail())
print(df.shape[0]) #no. of rows
print(df.shape[1]) #no. of columns
print(df.describe())
print(df.describe(include='all'))
print('*' * 50)
print("operations on columns")
print(df.columns.to_list())
#particular column
print(df['country'].head())
#multiple columns
print(df[['country','year']].head())
#unique values in a column
print(df['country'].unique())
#size of unique values in a column
print(df['country'].nunique())
print((df['country'].unique()).size)
arr1 = np.array(df['country'].unique())
print(arr1.shape[0])
#PRINT Unique values in a column
counts = (
    df["country"]
    .value_counts()
    .rename_axis("country")
    .reset_index(name="count")
)
print(counts)
#to change the column name
df.rename(columns={'population':'Population'}, inplace=True)
print(df.head())
#to remove the column
df.drop(columns=['continent'], inplace=True)
print(df.head())
df['year+10'] = df['year'] + 10
print(df.head())
#merge two columns
df['country_year'] = df['country'] + '_' + df['year'].astype(str)
print(df.head())
#Row operations
print(df.index) #All row
print(df.index[0]) #first row
#explicit Indexing
df.index=list(range(1,df.shape[0]+1))
print(df.head())
print(df.index[0])
df.index=df['country']
print(df.index)
#use country index and filter where county==India
india_rows = df.loc[df.index == "India"]
print(india_rows.drop(columns="country").reset_index())
india_rows = df.loc[df.index == "Afghanistan"]
print(india_rows.drop(columns="country").reset_index())

