import pandas as pd


# Creating IntervalIndex
interval_index = pd.interval_range(start=0, end=4, name='Intervals')

# Creating the DataFrame with IntervalIndex
df = pd.DataFrame({'Col1': [1, 3, 5, 7], 'Col2': [2, 4, 6, 8]}, index=interval_index)

# Display the DataFrame
# print("Input DataFrame:\n", df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)
