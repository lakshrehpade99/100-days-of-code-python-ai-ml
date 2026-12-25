# Day 26: Read a CSV Dataset
import pandas as pd

filename = input("CSV file path (example: students.csv): ").strip()
try:
    data = pd.read_csv(filename)
    print(data.head())
    print("\nRows and columns:", data.shape)
    print("\nColumn names:", list(data.columns))
except FileNotFoundError:
    print("File not found. Put the CSV in this folder or enter its full path.")



#output
    name  marks    city
0   Asha     85    Pune
1   Ravi     72  Mumbai
2   Neha     91  Nagpur
3  Kabir     68  Nashik

Rows and columns: (4, 3)

Column names: ['name', 'marks', 'city']