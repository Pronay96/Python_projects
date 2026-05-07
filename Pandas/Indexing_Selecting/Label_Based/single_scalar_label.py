import pandas as pd
import numpy as np

cat_inx = pd.CategoricalIndex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
# Creating a DataFrame
df = pd.DataFrame(np.random.randn(8, 4), index=cat_inx, columns=['A', 'B', 'C', 'D'])

print("Original DataFrame:\n", df)

print("\nAll rows for a specific column\n", df.loc[:, 'A'])
print("\nAll columns for a specific row\n", df.loc['c', :])
print("\nSpecific row: column\n", df.loc['e', 'C'])
