import numpy as np

arr = np.array([1, 2, 3])
arr2d = arr[np.newaxis, :]
print(arr2d)
arr2nd_new = arr[:, np.newaxis]
print(arr2nd_new)

