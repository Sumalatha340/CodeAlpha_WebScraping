import pandas as pd

# Load dataset
df = pd.read_csv("data/dataset.csv")

print("\n===== DATASET PREVIEW =====")
print(df.head())

print("\n===== DATASET INFORMATION =====")
print(df.info())

print("\n===== DATASET SHAPE =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n===== COLUMN NAMES =====")
print(df.columns.tolist())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== SAMPLE STATISTICS =====")
print(df.describe(include="all"))

print("\n===== ANALYSIS COMPLETED =====")