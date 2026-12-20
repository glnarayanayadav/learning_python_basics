import numpy as np
arr1 = np.array([1, 2, 3])
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
arr3 = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])

print("arr1:")
print("shape:", arr1.shape)
print("dimension:", arr1.ndim)
print("size:", arr1.size)
print("data type:", arr1.dtype)
print()

print("arr2:")
print("shape:", arr2.shape)
print("dimension:", arr2.ndim)
print("size:", arr2.size)
print("data type:", arr2.dtype)
print()

print("arr3:")
print("shape:", arr3.shape)
print("dimension:", arr3.ndim)
print("size:", arr3.size)
print("data type:", arr3.dtype)
print()

arr4 = np.array([[1., 2., 3., 4.],
                [5., 6., 7., 8.],
                [9., 10., 11., 12.],
                [13., 14., 15., 16.],
                [17., 18., 19., 20.]])
print("arr4:")
print("shape:", arr4.shape)
print("dimension:", arr4.ndim)
print("size:", arr4.size)
print("data type:", arr4.dtype)