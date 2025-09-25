#methods and operations in Numpy arrays
import numpy as np
arr=np.array([1,2,3,4,5])
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)

#b.creating arrays with numpy
print(np.zeros(5))
print(np.ones(5))
print(np.arange(1.10,2))

#c.indexing and slicing
arr=np.array([10,20,30,40,50])
print(arr[0])
print(arr[-1])