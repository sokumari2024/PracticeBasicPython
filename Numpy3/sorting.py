import numpy as np
arr1=np.array([[1, 8, 3], [4, 2, 6]])
print(f"shape of Original array: {arr1.shape}")
print(f"Original array: {arr1}")
arr2=np.sort(arr1, axis=1) #rows are sorted
print(f"shape of Sorted array: {arr2.shape}")
print(f"Sorted array: {arr2}")
arr3=np.sort(arr1, axis=0) #columns are sorted
print(f"shape of Sorted array: {arr3.shape}")
print(f"Sorted array: {arr3}")
arr4=np.sort(arr1, axis=None) #flattened array is sorted
print(f"shape of Sorted array: {arr4.shape}")
print(f"Sorted array: {arr4}")