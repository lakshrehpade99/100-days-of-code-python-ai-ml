# Day 21: NumPy Introduction
import numpy as np

values = np.array([10, 20, 30, 40, 50])
print("Array:", values)
print("Shape:", values.shape)
print("Mean:", values.mean())
print("Maximum:", values.max())

#Output
Array: [10 20 30 40 50]
Shape: (5,)
Mean: 30.0
Maximum: 50

print(values * 2)            # [ 20  40  60  80 100]
print([10, 20, 30] * 2)      # a plain list just repeats: [10, 20, 30, 10, 20, 30]