import numpy as np
arr1=np.array([[6, 6, 4, 7, 9],  
               [0, 2, 2, 9, 3],  
               [6, 0, 2, 5, 2],  
               [2, 4, 3, 5, 5]])
shape1 = arr1.shape
print(f"Shape of arr1: {shape1}")
r1,c1 = shape1
print(f"Number of rows in arr1: {r1}")
print(f"Number of columns in arr1: {c1}")
arr2=np.array([[8, 6, 6, 8, 3],  
               [2, 7, 0, 3, 1],  
               [3, 2, 1, 5, 2],  
               [7, 0, 7, 6, 8], 
               [1, 5, 6, 4, 5]])  

shape2 = arr2.shape
print(f"Shape of arr2: {shape2}")
r2,c2 = shape2
print(f"Number of rows in arr2: {r2}")
print(f"Number of columns in arr2: {c2}")

def specific_element(arr1, arr2):
    if arr1.shape[1] == arr2.shape[0]:
        result = np.matmul(arr1, arr2)
        print(f"Multiplication result: {result}")
        #specific_element = result[r1:r2, c1:c2]
        return result
    else:
        return -1

#vactorized_result = np.vectorize(specific_element, otypes=[object])
result = specific_element(arr1, arr2)
print(f"Result of matrix multiplication: {result}")
sliced_result = result[1:3, 2:4]
print(f"Sliced result (specific elements): {sliced_result}")

