import pandas as pd
import numpy as np


# Create a DataFrame with random numbers
df = pd.DataFrame(np.random.randn(3, 4), columns=list('ABCD'))
print("DataFrame:\n", df)

# Exploring Attributes
print("Datatype of DataFrame:\n", df.dtypes)
print("Index of DataFrame: ", df.index)
print("Columns of DataFrame: ", df.columns)
print("Values of DataFrame\n: ", df.values)
print("Shape of DataFrame: ", df.shape)
print("Number of dimensions of DataFrame: ", df.ndim)
print("Size of DataFrame: ", df.size)
print("Is DataFrame empty: ", df.empty)
