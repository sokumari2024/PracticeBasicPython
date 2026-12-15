import numpy as np

num_rows = int(input("Enter the number of rows: "))
num_columns = int(input("Enter the number of columns: "))

arr2 = np.array(
    [
        [
            int(input(f"Enter value for row {row + 1}, column {column + 1}: "))
            for column in range(num_columns)
        ]
        for row in range(num_rows)
    ],
    dtype=int,
)

print("Your 2D array:")
print(arr2)

sliced_array = arr2[1:4,1:4]  # Slicing rows 1 to 3 and columns 1 to 3
print("Sliced array:")
print(sliced_array)
reverse_array = np.flip(sliced_array, axis=0)
print("Rows in reverse order:")
print(reverse_array)
