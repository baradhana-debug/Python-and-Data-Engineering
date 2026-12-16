import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
marks = np.array([
    [80, 75, 90],
    [70, 85, 80],
    [90, 95, 85],
    [60, 70, 75]
])
print("NUMPY")
print("Marks:")
print(marks)

print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1))

print("Subject averages:", marks.mean(axis=0))
new_marks = marks + 5
print("Marks after grace marks:")
print(new_marks)
weights = np.array([0.3, 0.3, 0.4])
weighted_scores = np.dot(new_marks, weights)
print("Weighted scores:", weighted_scores)


import pandas as pd
df = pd.read_csv("employees.csv")
print("PANDAS")
print(df)
print("Data Information:")
df.info()

print("Description:")
print(df.describe())

print("Using loc:")
print(df.loc[0:2, ["name", "salary"]])

print("Using iloc:")
print(df.iloc[0:3, 0:3])

print("Employees with salary above 50000:")
print(df[df["salary"] > 50000])



print("\nDATA CLEANING ")

print("Missing values:")
print(df.isnull().sum())

median_salary = df["salary"].median()
df["salary"] = df["salary"].fillna(median_salary)

print("Median salary:", median_salary)

df = df.drop_duplicates()
print("After removing duplicates:")
print(df)

df["id"] = df["id"].astype(int)
df["salary"] = df["salary"].astype(int)

print("Corrected data types:")
print(df.dtypes)

print("Cleaned employee data:")
print(df)

print("\nGROUPBY")
department_stats = df.groupby("department").agg(
    headcount=("name", "count"),
    average_salary=("salary", "mean"),
    maximum_salary=("salary", "max")
)
print(department_stats)
departments = pd.read_csv("departments.csv")

inner_join = pd.merge(
    df,
    departments,
    on="department",
    how="inner"
)

print("\nINNER JOIN:")
print(inner_join)

left_join = pd.merge(
    df,
    departments,
    on="department",
    how="left"
)

print("LEFT JOIN:")
print(left_join)

outer_join = pd.merge(
    df,
    departments,
    on="department",
    how="outer",
    indicator=True
)

print("OUTER JOIN:")
print(outer_join)

empty_departments = outer_join[
    outer_join["_merge"] == "right_only"
]
print("Departments with no employees:")
print(empty_departments["department"])


import matplotlib.pyplot as plt
department_salary = df.groupby("department")["salary"].mean()

plt.figure(figsize=(8, 5))

plt.bar(
    department_salary.index,
    department_salary.values,
    label="Average Salary"
)

plt.title("Average Salary by Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.legend()

plt.savefig("bar_chart.png")
plt.show()

print("Insight: The Finance department has the highest average salary.")

plt.figure(figsize=(8, 5))

plt.hist(
    df["salary"],
    bins=5,
    color="skyblue",
    label="Employee Salary"
)

plt.title("Employee Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")
plt.legend()
plt.savefig("histogram.png")
plt.show()
print("Insight: The histogram shows how employee salaries are distributed.")
plt.figure(figsize=(8, 5))

plt.scatter(
    df["id"],
    df["salary"],
    color="green",
    label="Employees"
)
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_chart.png")
plt.show()
print("The scatter plot shows the salary differences between employees.")
plt.figure(figsize=(8, 5))

plt.plot(
    df["id"],
    df["salary"],
    marker="o",
    color="red",
    label="Salary"
)

plt.title("Employee Salary Trend")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()

plt.savefig("line_chart.png")
plt.show()
print("Insight: The line chart shows how salaries vary across employee IDs.")
