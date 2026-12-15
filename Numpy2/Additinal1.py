import numpy as np

num_rows = int(input("Enter the number of rows: "))
num_columns = int(input("Enter the number of columns: "))
arr1 = np.array(
    [
        [
            int(input(f"Enter value for row {row + 1}, column {column + 1}: "))
            for column in range(num_columns)
        ]
        for row in range(num_rows)
    ]
)
print("Your array:", arr1)

k=int(input("Enter the value of k: "))
result = np.all(arr1 > k)
print(f"Result: {result}")

