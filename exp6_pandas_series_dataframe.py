# Ex.No.6 - Analysis of Student Dataset using Pandas Series and DataFrame
import pandas as pd

marks = pd.Series([85, 95, 75, 90, 95],
                  index=["A", "B", "C", "D", "E"])
print("--- Pandas Series ---")
print(marks)

data = {
    "RollNo": [101, 102, 103, 104, 105],
    "Name": ["AJAY", "BALA", "CHITRA", "DEENA", "EZHIL"],
    "Department": ["CSE", "CSE", "ECE", "CSE", "ECE"],
    "Mark": [85, 95, 75, 90, 95]
}
df = pd.DataFrame(data)
print("\n--- DataFrame ---")
print(df)

print("\nAverage Mark:", round(df["Mark"].mean(), 2))
print("\nStudents scoring above 85:")
print(df[df["Mark"] > 85])
