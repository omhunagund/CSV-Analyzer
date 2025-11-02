import pandas as pd

# Load CSV file
df = pd.read_csv(r"C:\Users\omhun\OneDrive\Documents\CSV-Analyzer\Data\titanic.csv")

# Display first 5 rows
print("Preview of Dataset:")
print(df.head())

# Basic info about dataset
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Get quick statistics for numerical columns
print("\nSummary Statistics:")
print(df.describe())

# Unique values per column
print("\nUnique Values:")
print(df.nunique())

# Value counts for categorical columns
print("\nPassenger Class Distribution:")
print(df['Pclass'].value_counts())

# Fill missing values for numerical columns with median
df['Age'] = df['Age'].fillna(df['Age'].median())

# Fill missing categorical values with mode
df['Embarked'] = df['Embarked'].fillna(df['Embarked'].mode()[0])

# Drop duplicates
df = df.drop_duplicates()

print("\nAfter Cleaning:")
print(df.info())

# Filter rows based on a condition
high_fare = df[df['Fare'] > 100]
print(f"\nPassengers with Fare > 100: {len(high_fare)}")

# Group by class and calculate average fare
avg_fare_by_class = df.groupby('Pclass')['Fare'].mean()
print("\nAverage Fare by Passenger Class:")
print(avg_fare_by_class)

import matplotlib.pyplot as plt
import seaborn as sns

# Histogram for Age
sns.histplot(df['Age'], kde=True)
plt.title("Age Distribution")
plt.show()

# Bar chart for Passenger Class
sns.countplot(x='Pclass', data=df)
plt.title("Passenger Class Count")
plt.show()

# Export cleaned dataset
df.to_csv("titanic_cleaned.csv", index=False)

# Save summary stats to CSV
summary = df.describe()
summary.to_csv("summary_stats.csv")
