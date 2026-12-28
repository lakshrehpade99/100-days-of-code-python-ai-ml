# Day 29: Data Cleaning
import pandas as pd

data = pd.DataFrame({
    "name": [" Asha ", "Ravi", "Asha ", None],
    "marks": [85, 72, 85, 60]
})
print("Before cleaning:\n", data)
data["name"] = data["name"].str.strip()
data = data.dropna(subset=["name"]).drop_duplicates()
print("\nCleaned data:\n", data)

#Output
Before cleaning:
      name  marks
0   Asha      85
1    Ravi     72
2   Asha      85
3     NaN     60

Cleaned data:
    name  marks
0  Asha     85
1  Ravi     72