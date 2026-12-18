import pandas as pd
import matplotlib.pyplot as plt

# 20 students and 5 subjects
df = pd.DataFrame({
    "Name": ["S"+str(i) for i in range(1,21)],
    "Math": [70+i for i in range(20)],
    "Science": [65+i for i in range(20)],
    "English": [60+i for i in range(20)],
    "Java": [75+i for i in range(20)],
    "Python": [80-i//2 for i in range(20)]
})

subjects = df.iloc[:, 1:]
df["Total"] = subjects.sum(axis=1)
df["Percentage"] = df["Total"] / 5

# Grade
df["Grade"] = df["Percentage"].apply(
    lambda x: "A" if x>=80 else "B" if x>=70 else "C" if x>=60 else "D" if x>=40 else "F"
)

print(df)
print("Average:", subjects.mean())

# Bar chart
subjects.mean().plot(kind="bar")
plt.title("Subject Average")
plt.grid()
plt.savefig("bar.png", dpi=300)
plt.show()

# Pie chart
df["Grade"].value_counts().plot(kind="pie", autopct="%1.1f%%", explode=[0.1]+[0]*(df["Grade"].nunique()-1))
plt.title("Grade Distribution")
plt.savefig("pie.png", dpi=300)
plt.show()

# Histogram
df["Percentage"].plot(kind="hist", bins=5, edgecolor="black")
plt.title("Percentage Distribution")
plt.grid()
plt.savefig("histogram.png", dpi=300)
plt.show()
