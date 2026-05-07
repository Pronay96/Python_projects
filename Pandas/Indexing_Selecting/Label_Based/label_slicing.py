import pandas as pd
import numpy as np

cat_inx = pd.CategoricalIndex(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'])
# Creating a DataFrame
df = pd.DataFrame(np.random.randn(8, 4), index=cat_inx, columns=['A', 'B', 'C', 'D'])

print("Original DataFrame:\n", df)

print("\nSliced range of rows\n", df.loc['b': 'f', :])

print("\nSliced range of columns\n", df.loc[:, 'B': 'D'])

print("\nSliced range of rows and columns\n", df.loc['c': 'f', 'B': 'C'])
