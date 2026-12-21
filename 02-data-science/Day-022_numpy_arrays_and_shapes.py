# Day 22: NumPy Arrays and Shapes
import numpy as np

matrix = np.array([[1, 2, 3], [4, 5, 6]])
print("Matrix:\n", matrix)
print("Shape:", matrix.shape)
print("Dimensions:", matrix.ndim)
print("Element at row 2, column 3:", matrix[1, 2])


#output
Matrix:
 [[1 2 3]
 [4 5 6]]
Shape: (2, 3)
Dimensions: 2
Element at row 2, column 3: 6