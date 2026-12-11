import matplotlib.pyplot as plt
import seaborn as sns

# Data (4 Simple Lists)
country = ["USA", "Canada", "UK", "Germany","india"]
cases = [150000, 120000, 90000, 110000, 80000]
deaths = [15000, 12000, 9000, 11000, 8000]
recovered = [135000, 108000, 81000, 99000, 72000]

# Screen size set kiya
plt.figure(figsize=(12, 6))

# Plot 1: Line Chart
plt.subplot(2, 3, 1)
sns.lineplot(x=country, y=cases, marker="o")
plt.title("1. Cases by Country")

# Plot 2: Bar Chart
plt.subplot(2, 3, 2)
sns.barplot(x=country, y=deaths)
plt.title("2. Deaths by Country")

# Plot 3: Scatter Chart
plt.subplot(2, 3, 3)
sns.scatterplot(x=country, y=recovered)
plt.title("3. Recovered vs Country")

# Plot 4: Box Chart
plt.subplot(2, 3, 4)
sns.boxplot(y=cases)
plt.title("4. Cases Distribution")

# Plot 5: Pie Chart
plt.subplot(2, 3, 5)
plt.pie(cases, labels=country, autopct="%1.1f%%")
plt.title("5. Cases Distribution by Country")

# Plot 6: Histogram
plt.subplot(2, 3, 6)
sns.histplot(cases, bins=5, kde=True)
plt.title("6. Cases Distribution")

# Save aur Show
plt.tight_layout()
plt.savefig("dashboard.png")
plt.show()