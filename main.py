import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("students.csv")

print(df)
print("\nMissing values:")
print(df.isnull())

print("\nMissing values count:")
print(df.isnull().sum())
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
print("\nAfter filling missing values:")
print(df)
print("\nDuplicate rows before removing:")
print(df.duplicated().sum())

df = df.drop_duplicates()
print("\nDuplicate rows after removing:")
print(df.duplicated().sum())
df.to_csv("cleaned_students.csv", index=False)
print(df)
plt.bar(df["Name"], df["Marks"])
plt.title("Students Marks")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.savefig("students_marks.png")
plt.show()