import numpy as np
arr= np.arange(0,9)
print(arr)
K= int(input("Enter the value of K: "))
def split_array(arr, K):
    new_arr = np.array_split(arr, K)
    return new_arr

split_arrays = split_array(arr, K)
print(split_arrays)