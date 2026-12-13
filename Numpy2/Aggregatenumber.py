import numpy as np
arr1=np.arange(1,13).reshape(3,4)
print(f"Shape of the array: {arr1.shape}")
print(f"Array:\n{arr1}")
print(f"Sum of all elements: {np.sum(arr1)}")
print(f"Mean of all elements: {np.mean(arr1)}")
print(f"Standard deviation of all elements: {np.std(arr1)}")

print(f"Sum of all columns: {np.sum(arr1,axis=0)}")
print(f"Sum of all rows: {np.sum(arr1,axis=1)}")