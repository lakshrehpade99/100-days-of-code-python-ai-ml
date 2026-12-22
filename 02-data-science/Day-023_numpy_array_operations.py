# Day 23: NumPy Array Operations
import numpy as np

marks = np.array([65, 72, 81, 90, 95])
print("After adding 5 bonus marks:", marks + 5)
print("Doubled:", marks * 2)
print("Above 80:", marks[marks > 80])
print("Standard deviation:", np.std(marks))




#Output 
After adding 5 bonus marks: [ 70  77  86  95 100]
Doubled: [130 144 162 180 190]
Above 80: [81 90 95]
Standard deviation: 11.074294559925702