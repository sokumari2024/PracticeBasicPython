import numpy as np
arr1=np.array([[0, 1, 2],[3, 4, 5], [6, 7, 8]])
print(arr1)
reverse_arr1columns = np.flip(arr1, axis=1)
print(f"Columns in reverse order: {reverse_arr1columns}")
