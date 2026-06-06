import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from mpl_toolkits.mplot3d import Axes3D

df = pd.read_csv("talabalar.csv")

# 1. Line Plot
plt.figure(figsize=(8,5))
plt.plot(df.index[:50], df["grades"][:50],
         color="blue",
         linestyle="-",
         linewidth=2,
         marker="o",
         markersize=5,
         label="Grades")
plt.title("Line Plot")
plt.xlabel("Index")
plt.ylabel("Grades")
plt.legend()
plt.grid(True)
plt.show()


# 2. Bar Chart
plt.figure(figsize=(8,5))
df["gender"].value_counts().plot(
    kind="bar",
    color=["skyblue","orange"],
    edgecolor="black"
)
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")
plt.show()


# 3. Histogram
plt.figure(figsize=(8,5))
plt.hist(
    df["grades"],
    bins=10,
    color="green",
    edgecolor="black",
    alpha=0.7
)
plt.title("Grades Histogram")
plt.xlabel("Grades")
plt.ylabel("Frequency")
plt.show()


# 4. Scatter Plot
plt.figure(figsize=(8,5))
plt.scatter(
    df.index,
    df["grades"],
    color="red",
    alpha=0.7,
    s=50
)
plt.title("Scatter Plot")
plt.xlabel("Index")
plt.ylabel("Grades")
plt.show()


# 5. Pie Chart
plt.figure(figsize=(7,7))
df["gender"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90,
    shadow=True
)
plt.ylabel("")
plt.title("Gender Pie Chart")
plt.show()


# 6. Box Plot
plt.figure(figsize=(8,5))
sns.boxplot(
    y=df["grades"],
    color="lightblue"
)
plt.title("Box Plot")
plt.show()


# 7. Area Plot
area_df = df["grades"].head(50)

plt.figure(figsize=(8,5))
plt.fill_between(
    area_df.index,
    area_df.values,
    color="purple",
    alpha=0.5
)
plt.plot(area_df.index, area_df.values, color="black")
plt.title("Area Plot")
plt.xlabel("Index")
plt.ylabel("Grades")
plt.show()


# 8. Violin Plot
plt.figure(figsize=(8,5))
sns.violinplot(
    y=df["grades"],
    color="pink"
)
plt.title("Violin Plot")
plt.show()


# 9. 3D Plot
fig = plt.figure(figsize=(8,6))
ax = fig.add_subplot(111, projection="3d")

x = np.arange(50)
y = df["grades"].head(50)
z = np.random.randint(1,100,50)

ax.scatter(
    x,
    y,
    z,
    c=z,
    cmap="viridis",
    s=50
)

ax.set_title("3D Scatter Plot")
ax.set_xlabel("X")
ax.set_ylabel("Grades")
ax.set_zlabel("Z")
plt.show()


# 10. Subplots
fig, ax = plt.subplots(2,2, figsize=(12,8))

ax[0,0].plot(df["grades"].head(50))
ax[0,0].set_title("Line")

ax[0,1].hist(df["grades"], bins=10)
ax[0,1].set_title("Histogram")

ax[1,0].scatter(df.index, df["grades"])
ax[1,0].set_title("Scatter")

df["gender"].value_counts().plot(
    kind="bar",
    ax=ax[1,1]
)
ax[1,1].set_title("Bar")

plt.tight_layout()
plt.show()
