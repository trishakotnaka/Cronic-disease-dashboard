import pandas as pd

# Load dataset
df = pd.read_csv("Health_data.csv")

# Preview first 10 rows
print(df.head(10))

# Column names
print("\nColumn Names:")
print(df.columns)

# Data types
print("\nData Types:")
print(df.dtypes)

# Shape
print("\nShape of Dataset:")
print(df.shape)