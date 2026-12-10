import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("dataset/flu_data.csv")

# Display Data
print(df.head())

# Total Cases
print("Total Cases:", df["Total_Cases"].sum())

# Total Deaths
print("Total Deaths:", df["Total_Deaths"].sum())

# Total Recovered
print("Total Recovered:", df["Recovered"].sum())

# Create Graph
df.plot(x="Country", y="Total_Cases",
        kind="bar", legend=False)

plt.title("Flu Virus Cases")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.tight_layout()
plt.savefig("flu_graph.png")
plt.show()
import matplotlib.pyplot as plt

plt.bar(df["Country"], df["Total_Cases"])

plt.title("Flu Virus Cases")
plt.xlabel("Country")
plt.ylabel("Total Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.boxplot(df["Total_Cases"])
plt.title("boxplot of total cases")
plt.ylabel("total cases")
plt.show()

plt.pie(df["Total_Cases"], labels=df["Country"], autopct="%1.1f%%")
plt.title("pie chart of total cases")
plt.show()