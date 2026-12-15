import numpy as np
arr = np.arange(0,2,0.5)
arr1 = 2*arr
print(f"shape of Original array: {arr.shape}")
print(f"Original array: {arr}")
print(f"shape of Modified array: {arr1.shape}")
print(f"Modified array: {arr1}")
if arr <= 0.6:
    print("condition satisfies")
else:
    print("condition doesn't satisfy") 