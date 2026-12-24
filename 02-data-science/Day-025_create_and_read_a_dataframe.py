# Day 25: Create and Read a DataFrame
import pandas as pd

students = pd.DataFrame({
    "name": ["Asha", "Ravi", "Neha", "Kabir"],
    "marks": [85, 72, 91, 68],
    "city": ["Pune", "Mumbai", "Nagpur", "Nashik"]
})
students.to_csv("students.csv", index=False)
loaded = pd.read_csv("students.csv")
print(loaded)

#Output
    name  marks    city
0   Asha     85    Pune
1   Ravi     72  Mumbai
2   Neha     91  Nagpur
3  Kabir     68  Nashik