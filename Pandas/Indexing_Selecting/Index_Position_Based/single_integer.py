import pandas as pd
import numpy as np


# Creating a DataFrame
df = pd.DataFrame(np.random.randn(8, 4), columns=['A', 'B', 'C', 'D'])

print("Original DataFrame:\n", df)

print("\nAll rows for a specific column\n", df.iloc[:, 3])
print("\nAll columns for a specific row\n", df.iloc[4, :])
print("\nSpecific row: column\n", df.iloc[4, 3])
