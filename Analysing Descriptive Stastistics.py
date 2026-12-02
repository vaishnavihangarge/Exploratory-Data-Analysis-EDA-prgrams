import pandas as pd
data={
    "Name":["Amit","Bhavya","Charan","Divya","Farhan","Gowri","Harish"],
    "Department":["AIML","CSE","AIML","ISE","CSE","AIML","ISE"],
    "Marks":[85,78,91,67,73,88,59],
    "Attendance":[92,88,95,76,82,90,68]
}
df=pd.DataFrame(data)
print("DESCRIPTIVE STATISTICS")
print(df[["Marks","Attendance"]].describe())
print("Average Marks:",df["Marks"].mean())
print("Average Attendance:",df["Attendance"].mean())

print("Highest Marks:",df["Marks"].max())
print("Lowest Marks:",df["Marks"].min())

print("\n STUDENTS WITH MARKS BELOW 70")
print(df[df["Marks"]<70])

print("\n HIGH-PERFORMING STUDENTS")
print(df[df["Marks"]>=85])
