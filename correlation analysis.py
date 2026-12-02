import pandas as pd
import matplotlib.pyplot as plt
data={
    "Marks":[65,72,78,81,85,88,92],
    "Attendance":[70,75,80,82,85,90,95],
    "StudyHours":[2,3,4,5,6,7,8]

}
df=pd.DataFrame(data)

correlation=df.corr()

print("Correlation Matrix:")
print(correlation)

plt.imshow(correlation,cmap="coolwarm")
plt.colorbar()
plt.xticks(range(len(correlation.columns)),correlation.columns)
plt.yticks(range(len(correlation.columns)),correlation.columns)
plt.title("Correlation Heat Map")
plt.show()
