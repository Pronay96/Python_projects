import pandas as pd
import numpy as np


# Creating a DataFrame
df = pd.DataFrame(np.random.randn(8, 4), columns=['A', 'B', 'C', 'D'])

print("Original DataFrame:\n", df)

print("\nAll rows for a specific column\n", df.iloc[:, 1: 3])
print("\nAll columns for a specific row\n", df.iloc[2: 6, :])
print("\nSpecific row: column\n", df.iloc[2: 6, 1: 3])
