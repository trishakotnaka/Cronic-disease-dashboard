#data processing and data cleaning

import pandas as pd

# Load data
df = pd.read_csv("health_data.csv")

# See exact column names
print(df.columns.tolist())

# Clean column names (remove spaces)
df.columns = df.columns.str.strip()

# Rename columns safely (only if they exist)
rename_dict = {
    'YearStart': 'Year',
    'LocationDesc': 'State',
    'Topic': 'Topic',
    'Question': 'Indicator',
    'Data_Value': 'Value',
    'StratificationCategory1': 'Category',
    'Stratification1': 'Subgroup'
}

df = df.rename(columns=rename_dict)

# Keep only required columns (if present)
required_cols = ['Year','State','Topic','Indicator','Value','Category','Subgroup']
df = df[[col for col in required_cols if col in df.columns]]

# Remove missing values
df = df.dropna()

# Check output
print(df.head())
print(df.shape)
print(df.isnull().sum())

# Save clean data
df.to_csv("clean_health_data.csv", index=False)


#visualization
import matplotlib.pyplot as plt

# State-wise analysis
df.groupby("State")["Value"].count().sort_values(ascending=False).head(10).plot(kind="bar")
plt.title("Top 10 States Analysis")
plt.show()

# Year-wise trend
df.groupby("Year")["Value"].count().plot(kind="line")
plt.title("Year-wise Trend")
plt.show()


