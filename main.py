import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

print("--- STARTING TASK 2: EXPLORATORY DATA ANALYSIS ---")

df = sns.load_dataset("tips")

print("\n### 1. First 5 Rows of the Dataset ###")
print(df.head())

print("\n### 2. Dataset Information ###")
print(df.info())

print("\n### 3. Statistical Summary ###")
print(df.describe())

print("\n### 4. Checking for Missing Values ###")
print(df.isnull().sum())

print("\n### 5. Grouped Analysis: Average Tip by Day ###")
print(df.groupby("day", observed=False)["tip"].mean())

print("\n--- STARTING TASK 3: DATA VISUALIZATION ---")
sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))
sns.histplot(df["total_bill"], kde=True, color="purple")
plt.title("Distribution of Total Restaurant Bills", fontsize=14)
plt.xlabel("Total Bill ($)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("total_bill_distribution.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.scatterplot(x="total_bill", y="tip", hue="time", style="smoker", data=df)
plt.title("Relationship Between Total Bill and Tip Amount", fontsize=14)
plt.xlabel("Total Bill ($)")
plt.ylabel("Tip ($)")
plt.legend(title="Time/Smoker")
plt.tight_layout()
plt.savefig("bill_vs_tip_scatter.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.boxplot(x="day", y="total_bill", data=df, palette="Set2", hue="day", legend=False)
plt.title("Total Bill Distribution by Day of the Week", fontsize=14)
plt.xlabel("Day of the Week")
plt.ylabel("Total Bill ($)")
plt.tight_layout()
plt.savefig("bill_by_day_boxplot.png")
plt.close()

print("\n[SUCCESS] Visualizations created and saved to your directory!")