import pandas as pd

print("===== EMPLOYEE RECORD MANAGEMENT SYSTEM =====")

a = {
    "Emp_ID": [101, 102, 103, 104, 105],
    "Name": ["Aman", "Riya", "Karan", "Neha", "Vikram"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [55000, 48000, 62000, 58000, 70000]
}

b = pd.DataFrame(a)

print("\n--- 1. Employee Table ---")
print(b.to_string(index=False))

print("\n--- 2. Basic DataFrame Information ---")

print("Shape:", b.shape)
print("Columns:", list(b.columns))

print("\nFirst 3 Rows:")
print(b.head(3).to_string(index=False))

print("\n--- 3. Salary Summary ---")

c = b["Salary"].mean()
d = b["Salary"].max()
e = b["Salary"].min()

print("Average Salary:", c)
print("Highest Salary:", d)
print("Lowest Salary:", e)

b["Bonus"] = b["Salary"] * 0.10

print("\nUpdated Table with 10% Bonus:")
print(b.to_string(index=False))

f = input("\nEnter Department to search (IT / HR / Finance): ")

g = b[b["Department"].str.upper() == f.upper()]

print("\n--- Employees in", f.upper(), "Department ---")

if g.empty:
    print("No employees found")
else:
    print(g.to_string(index=False))