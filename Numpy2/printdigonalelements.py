import numpy as np
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print("diagonal elements:", arr[0, 0], arr[1, 1], arr[2, 2])
print("diagonal elements:", arr[[0, 1, 2], [0, 1, 2]])
print("Diagonal elements:", np.diag(arr))
print(f"Shape of the array: {arr.shape}")
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        if i == j:
            print(arr[i, j])