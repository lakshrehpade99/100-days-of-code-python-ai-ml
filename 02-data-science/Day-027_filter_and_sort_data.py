# Day 27: Filter and Sort Data
import pandas as pd

data = pd.DataFrame({
    "student": ["Asha", "Ravi", "Neha", "Kabir"],
    "marks": [85, 72, 91, 68]
})
print("Students scoring at least 80:")
print(data[data["marks"] >= 80])
print("\nSorted by marks:")
print(data.sort_values("marks", ascending=False))


#output
Students scoring at least 80:
  student  marks
0    Asha     85
2    Neha     91

Sorted by marks:
  student  marks
2    Neha     91
0    Asha     85
1    Ravi     72
3   Kabir     68