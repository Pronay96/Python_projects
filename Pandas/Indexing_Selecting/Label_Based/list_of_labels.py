import pandas as pd
import numpy as np

cat_inx = pd.CategoricalIndex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
# Creating a DataFrame
df = pd.DataFrame(np.random.randn(8, 4), index=cat_inx, columns=['A', 'B', 'C', 'D'])

print("Original DataFrame:\n", df)

print("\nList of columns\n", df.loc[:, ['B', 'C']])
print("\nList of rows\n", df.loc[['c', 'e'], :])
print("\nList of specific rows and cells\n", df.loc[['c', 'e'], ['B', 'C']])