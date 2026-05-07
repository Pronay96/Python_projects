import pandas as pd


# Create DatetimeIndex
datetime_inx = pd.DatetimeIndex(["2025-09-04 10:34:00", "2025-09-03 11:00:00"], name='Timestamp')

# Create DataFrame with DatetimeIndex
df = pd.DataFrame({'Users': ['Pronay', 'Mina'], 'Actions': ['Read', 'Write']}, index=datetime_inx)

# Display the DataFrame
# print("Input DataFrame:\n", df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)
