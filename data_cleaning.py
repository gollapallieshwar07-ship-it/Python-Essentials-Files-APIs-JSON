import pandas as pd
import numpy as np
import time

# 1. Load the Titanic dataset
df = pd.read_csv("titanic.csv")

print("========== ORIGINAL DATASET ==========")
print(df.head())

# 2. Inspect dataset structure
print("\n========== DATASET INFORMATION ==========")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# 3. Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Embarked"] = df["Embarked"].fillna(
    df["Embarked"].mode()[0]
)
df["Cabin"] = df["Cabin"].fillna("Unknown")

# 4. Remove duplicate records
df.drop_duplicates(inplace=True)

# 5. Correct data types
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df["Fare"] = pd.to_numeric(df["Fare"], errors="coerce")
df["Survived"] = df["Survived"].astype(int)
df["Pclass"] = df["Pclass"].astype(int)

print("\n========== CLEANED DATA ==========")
print(df.isnull().sum())
print("\nData Types:")
print(df.dtypes)

# 6. Filter data
print("\n========== FILTERING ==========")
survived_passengers = df[df["Survived"] == 1]
print("Survived Passengers:")
print(survived_passengers.head())

# 7. Sort data
print("\n========== SORTING ==========")
sorted_data = df.sort_values(by="Age", ascending=False)
print(sorted_data[["Name", "Age"]].head())

# 8. Group and aggregate data
print("\n========== GROUPING AND AGGREGATION ==========")
grouped_data = df.groupby("Pclass").agg(
    Total_Passengers=("PassengerId", "count"),
    Average_Age=("Age", "mean"),
    Average_Fare=("Fare", "mean"),
    Survival_Rate=("Survived", "mean")
)

print(grouped_data)

# 9. NumPy vectorized calculation
print("\n========== NUMPY VECTORIZED CALCULATION ==========")

fares = df["Fare"].to_numpy()

start = time.time()
numpy_result = fares * 1.10
numpy_time = time.time() - start

print("NumPy Result (first 5):", numpy_result[:5])
print("NumPy Execution Time:", numpy_time)

# 10. Equivalent Python loop calculation
print("\n========== PYTHON LOOP CALCULATION ==========")

start = time.time()
loop_result = []

for fare in fares:
    loop_result.append(fare * 1.10)

loop_time = time.time() - start

print("Python Loop Result (first 5):", loop_result[:5])
print("Python Loop Execution Time:", loop_time)

# 11. Compare both calculations
print("\n========== PERFORMANCE COMPARISON ==========")

print("Results are equal:",
      np.allclose(numpy_result, loop_result))

print("NumPy Time:", numpy_time)
print("Python Loop Time:", loop_time)

# 12. Save cleaned dataset
df.to_csv("cleaned_titanic.csv", index=False)

print("\nCleaned dataset saved successfully!")