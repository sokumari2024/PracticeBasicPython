import numpy as np
arr1=np.array([1, 2, 3, 4, 5, 6])
arr1=np.arange(1, 7)
print(f"Original array: {arr1}")
arr2=arr1.reshape(3, 2)
print(f"Reshaped array: {arr2}")