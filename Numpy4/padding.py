import numpy as np
n=int(input("Enter the number of rows: "))
m=int(input("Enter the number of columns: "))
arr = np.arange(n*m).reshape(n,m)
padded_arr = np.pad(arr, pad_width=1, mode="constant", constant_values=0)
print(padded_arr)