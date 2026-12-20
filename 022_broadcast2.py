import numpy as np

arr1 = np.array([1, 2, 3, 4, 5, 6])
arr2 = np.array([1])
arr3 = np.array([[1], [2]])
arr4 = np.array([[1], [2], [3]])
arr5 = np.array([[1], [2], [3], [4]])
print(arr1 + arr2)  # Broadcasting: adding a scalar to an array
print(arr1 + arr3)  # Broadcasting: adding a 1D array to another 1D array
