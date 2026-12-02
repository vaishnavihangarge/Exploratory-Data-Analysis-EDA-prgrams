import pandas as pd
import matplotlib.pyplot as plt
data={
    "Name":["Amit","Bhavya","Charan","Divya","Farhan","Gowri","Harish"],
    "Department":["AIML","CSE","AIML","ISE","CSE","AIML","ISE"]
}
df=pd.DataFrame(data)

dept_count=df["Department"].value_counts()

plt.bar(dept_count.index,dept_count.values)
plt.xlabel("Department")
plt.ylabel("Number of Students")
plt.title("Students by Department")
plt.show()

plt.pie(dept_count.values,labels=dept_count.index,autopct="%1.1f%%")
plt.title("Department-wise Student Distribution")
plt.show()
