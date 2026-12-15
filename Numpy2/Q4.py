import numpy as np
arr1=np.array([85, 18, 2, 57, 65, 44])
output=arr1[arr1>40]
print(f"shape of Original array: {arr1.shape}")
print(f"Original array: {arr1}") 
print(f"shape of Modified array: {output.shape}")
print(f"Modified array: {output}")   