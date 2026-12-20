import numpy as np

arr1 = np.array([1, 2, 3])
arr2 = np.array([4, 5, 6])

print(arr1 + arr2)  # Element-wise addition
print(arr1 - arr2)  # Element-wise subtraction
print(arr1 * arr2)  # Element-wise multiplication
print(arr1 / arr2)  # Element-wise division
print(arr1 ** 2)    # Element-wise exponentiation

print(arr1 + 10)  # Broadcasting: adding a scalar to an array
print(arr1 * 2)   # Broadcasting: multiplying an array by a scalar