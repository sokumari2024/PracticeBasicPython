import numpy as np

n = int(input("Enter the matrix size n: "))
matrix = np.array(
    [
        [
            int(input(f"Enter value for row {row + 1}, column {column + 1}: "))
            for column in range(n)
        ]
        for row in range(n)
    ],
    dtype=int,
)

print(f"Your {n} x {n} matrix:")
print(matrix)
transposed_matrix = np.flip(matrix, axis=0)
print(f"Transposed matrix: {transposed_matrix}")

