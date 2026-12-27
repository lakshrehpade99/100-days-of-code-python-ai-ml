# Day 28: Handle Missing Values
import pandas as pd

data = pd.DataFrame({
    "age": [19, None, 20, 21, None],
    "score": [80, 75, None, 90, 85]
})
print("Before cleaning:\n", data)
data["age"] = data["age"].fillna(data["age"].median())
data["score"] = data["score"].fillna(data["score"].mean())
print("\nAfter filling missing values:\n", data)



#output
Before cleaning:
     age  score
0  19.0   80.0
1   NaN   75.0
2  20.0    NaN
3  21.0   90.0
4   NaN   85.0

After filling missing values:
     age  score
0  19.0   80.0
1  20.0   75.0
2  20.0   82.5
3  21.0   90.0
4  20.0   85.0