import pandas as pd
import matplotlib.pyplot as plt

# 1. Load Dataset
df = pd.read_csv("flu_data.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Check required columns
required = ["Country", "Total_Cases",
            "Total_Deaths", "Recovered"]

for col in required:
    if col not in df.columns:
        raise ValueError(f"Column missing: {col}")

# Convert numerical columns
for col in ["Total_Cases", "Total_Deaths", "Recovered"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=required)

# Sort data
df = df.sort_values("Total_Cases", ascending=False)

# Take Top 10 Countries
top10 = df.head(10)
top5 = df.head(5)

# Create 6 Graphs in One Figure
fig, ax = plt.subplots(2, 3, figsize=(18, 10))

# Graph 1: Bar Chart
ax[0, 0].bar(top10["Country"], top10["Total_Cases"])
ax[0, 0].set_title("Country-wise Total Cases")
ax[0, 0].set_xlabel("Country")
ax[0, 0].set_ylabel("Total Cases")
ax[0, 0].tick_params(axis="x", rotation=45)

# Graph 2: Line Chart
ax[0, 1].plot(
    top10["Country"],
    top10["Total_Cases"],
    marker="o"
)
ax[0, 1].set_title("Flu Cases Trend")
ax[0, 1].set_xlabel("Country")
ax[0, 1].set_ylabel("Total Cases")
ax[0, 1].tick_params(axis="x", rotation=45)

# Graph 3: Pie Chart
ax[0, 2].pie(
    top5["Total_Cases"],
    labels=top5["Country"],
    autopct="%1.1f%%"
)
ax[0, 2].set_title("Top 5 Countries Cases Percentage")

# Graph 4: Horizontal Bar Chart
ax[1, 0].barh(
    top10["Country"],
    top10["Total_Deaths"]
)
ax[1, 0].set_title("Country-wise Total Deaths")
ax[1, 0].set_xlabel("Total Deaths")
ax[1, 0].invert_yaxis()

# Graph 5: Scatter Plot
ax[1, 1].scatter(
    df["Total_Cases"],
    df["Total_Deaths"]
)
ax[1, 1].set_title("Cases vs Deaths")
ax[1, 1].set_xlabel("Total Cases")
ax[1, 1].set_ylabel("Total Deaths")

# Graph 6: Histogram
ax[1, 2].hist(
    df["Total_Cases"],
    bins=10
)
ax[1, 2].set_title("Flu Cases Distribution")
ax[1, 2].set_xlabel("Total Cases")
ax[1, 2].set_ylabel("Frequency")

# Main Title
fig.suptitle("Flu Virus Data Analysis - 6 Graphs",
             fontsize=18)

# Adjust Layout
plt.tight_layout()

# Save All Graphs
plt.savefig("flu_6_graphs.png", dpi=300)

# Display All Graphs
plt.show()

print("Graph saved as flu_6_graphs.png")