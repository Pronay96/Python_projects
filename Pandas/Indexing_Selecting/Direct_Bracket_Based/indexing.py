import pandas as pd
import numpy as np


# Creating DataFrame
df = pd.DataFrame(np.random.randn(8, 4), columns=['A', 'B', 'C', 'D'])

print("Original DataFrame:\n", df)

# Single Column
print("\nSingle Column from DataFrame\n", df['B'])
print("\nMultiple Columns from DataFrame\n", df[['A', 'C']])
print("\nRow slicing in DataFrame\n", df[3: 5])