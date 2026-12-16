import numpy as np
M=int(input("Enter the number of rows: "))
N=int(input("Enter the number of columns: "))
if M>=4:
    arr = np.arange(M*N).reshape(M, N)
    print(arr)
else:
    print("Number of rows should be greater than 4.")
def split_array(arr):
    new_arr = np.hsplit(arr, [2,3])
    return new_arr

split_arrays = split_array(arr)
print(split_arrays)