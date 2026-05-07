import pandas as pd


# Creating CategoricalIndex
categories = pd.CategoricalIndex(['a', 'b', 'a', 'c'], name='Category')

# Creating the DataFrame
df = pd.DataFrame({'Col1': [50, 70, 90, 60], 'Col2': [1, 3, 5, 8]}, index=categories)

# Display the DataFrame
# print("Input DataFrame:\n", df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)
