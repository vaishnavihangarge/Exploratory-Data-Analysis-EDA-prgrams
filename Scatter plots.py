import pandas as pd
import matplotlib.pyplot as plt
data={
    "Name":["Amit","Bhavya","Charan","Divya","Farhan","Gowri","Harish"],
    "Marks":[65,72,78,81,85,88,92],
    "Attendance":[70,75,80,82,85,90,95]
}
df=pd.DataFrame(data)
plt.plot(df["Name"],df["Marks"],marker="o")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.title("Student Marks")
plt.show()

plt.scatter(df["Attendance"],df["Marks"])
plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.title("Attendance vs Marks")
plt.show()
