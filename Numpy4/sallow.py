import numpy as np
arr = np.arange(0,8)
print(arr)
arr1=arr
print(arr1)
arr[0]=10
print(arr)
print(arr1)
arr3=2*arr
print(arr3)
print(np.shares_memory(arr, arr1))
print(np.shares_memory(arr, arr3))