import pandas as pd

# 1. Load the dataset (update the filename if needed)
df = pd.read_csv("set_a_timing.csv")

# 2. Explore the dataset
print(" Dataset shape (rows, columns):", df.shape)
print("\n Columns:", df.columns.tolist())
print("\n First few rows:\n", df.head())
print("\n Missing values per column:\n", df.isnull().sum())

# 3. Basic cleaning
print("\n✨ Cleaning the dataset...")

# Remove duplicates
before = df.shape[0]
df = df.drop_duplicates()
after = df.shape[0]
print(f"Removed {before - after} duplicate rows.")

# Drop rows with missing values
before = df.shape[0]
df = df.dropna()
after = df.shape[0]
print(f"Dropped {before - after} rows with missing values.")

# Optional: rename columns if needed
df = df.rename(columns={"fname": "filename", "cycle": "cycle_type"})

# 4. Save cleaned dataset
df.to_csv("set_a_timing_clean.csv", index=False)
print("\n✅ Cleaned dataset saved as 'set_a_timing_clean.csv'")
print("🔍 Column names in dataset:")
print(df.columns.tolist())


import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("set_a_timing_clean.csv")

print("\n Dataset Overview:")
print(df.info())
print("\n First few rows:\n", df.head())

# -----------------------
# 1. Value Counts
# -----------------------
print("\n Heartbeat Cycle Distribution:")
print(df["cycle_type"].value_counts())

print("\n Heart Sound Labels:")
print(df["sound"].value_counts())

print("\n Recording Locations:")
print(df["location"].value_counts())

# -----------------------
# 2. Visualizations
# -----------------------

# Heartbeat cycle distribution
plt.figure(figsize=(6,4))
df["cycle_type"].value_counts().plot(kind="bar", color="skyblue")
plt.title("Distribution of Heartbeat Cycles")
plt.xlabel("Cycle Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("heartbeat_cycles.png")
print(" Saved chart: heartbeat_cycles.png")

# Heart sound distribution
plt.figure(figsize=(6,4))
df["sound"].value_counts().plot(kind="bar", color="lightcoral")
plt.title("Distribution of Heart Sounds")
plt.xlabel("Sound Label")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("heart_sounds.png")
print(" Saved chart: heart_sounds.png")

# Location distribution
plt.figure(figsize=(6,4))
df["location"].value_counts().plot(kind="bar", color="lightgreen")
plt.title("Recording Locations")
plt.xlabel("Location")
plt.ylabel("Count")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("locations.png")
print(" Saved chart: locations.png")

# -----------------------
# 3. Cross-tab analysis
# -----------------------

# Example: how sound type varies by location
cross_tab = pd.crosstab(df["location"], df["sound"])
print("\n Crosstab of Location vs. Heart Sound:\n", cross_tab)

cross_tab.plot(kind="bar", stacked=True, figsize=(8,6))
plt.title("Heart Sounds by Recording Location")
plt.xlabel("Location")
plt.ylabel("Count")
plt.legend(title="Sound")
plt.tight_layout()
plt.savefig("sound_by_location.png")
print(" Saved chart: sound_by_location.png")

