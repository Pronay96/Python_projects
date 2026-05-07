import pandas as pd


# Creating MultiIndex
arrays = [[1, 1, 2, 2], ['red', 'blue', 'red', 'blue']]
multi_inx = pd.MultiIndex.from_arrays(arrays, names=('Number', 'Colour'))

# Creating the DataFrame with Multiindex
df = pd.DataFrame({'Col1': [1, 3, 5, 7], 'Col2': [2, 4, 6, 8]}, index=multi_inx)

# Display the DataFrame
# print("Input DataFrame:\n", df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)
