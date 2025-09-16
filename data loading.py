import pandas as pd

# Load dataset
df = pd.read_csv("metadata.csv")
print(df.head())

print("Shape:", df.shape)

print(df.info())

# Missing values
print(df.isnull().sum().head(20))
