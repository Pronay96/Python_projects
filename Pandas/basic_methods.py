import pandas as pd
import numpy as np

# Create DataFrame with random numbers
df = {'Name': pd.Series(['Tom', 'James', 'Ricky', 'Vin', 'Steve', 'Smith', 'Jack']),
      'Age': pd.Series([25, 26, 25, 23, 30, 29, 23]),
      'Rating': pd.Series([4.23, 3.24, 3.98, 2.56, 3.20, 4.6, 3.8])}

# Create a DataFrame
df = pd.DataFrame(df)
df.index.name = 'Id'
print("Our DataFrame is:")
print(df)

# Using the basic methods
print("First 5 elements of the DataFrame\n", df.head())
print("First 3 elements of the DataFrame\n", df.head(3))
print("Last 5 elements of the DataFrame\n", df.tail())
print("Last 3 elements of the DataFrame\n", df.tail(3))
print("Information of DataFrame")
df.info()
print("\nDescriptive statistics of the DataFrame:\n", df.describe())
