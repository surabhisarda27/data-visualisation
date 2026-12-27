import numpy as np
arr1 = np.array([1,2,3,4,5])
arr2 = np.array([[1,2,3], [4,5,6]])
#c) Print the shape and data type of the 2D array.
print(arr2.shape)
print(arr2.dtype)
#d) Add 5 to every element of the 1D array and display the result.
print(arr1 + 5)
#e) Multiply every element of the 1D array by 2 and display the result.
print(arr1 * 2)
#f) Perform element-wise addition of the 1D array with another array [10, 20, 30, 40, 50] and display the output.
arr3 = np.array([10,20,30,40,50])
print(arr3 + arr1)