# Day 24: Pandas Introduction
import pandas as pd

data = {
    "name": ["Asha", "Ravi", "Neha"],
    "marks": [85, 72, 91],
    "passed": [True, True, True]
}
frame = pd.DataFrame(data)
print(frame)
print("\nSummary:")
print(frame.describe())


#output
   name  marks  passed
0  Asha     85    True
1  Ravi     72    True
2  Neha     91    True

Summary:
           marks
count   3.000000
mean   82.666667
std     9.712535
min    72.000000
25%    78.500000
50%    85.000000
75%    88.000000
max    91.000000