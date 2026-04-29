import pandas as pd

# Read the data

df = pd.read_csv('heart.csv')
df = df.rename(columns={'sex': 'gender'})   

# Show first 5 rows
print("First 5 rows of data:")
print(df.head())

# Show shape (rows, columns)
print("\nShape of data:", df.shape)

# Show column names
print("\nColumn names:")
print(df.columns.tolist())