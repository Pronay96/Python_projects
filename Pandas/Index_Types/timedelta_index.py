import pandas as pd


# Create TimeDeltaIndex using range
timedelta_inx = pd.timedelta_range('0 days', periods=3, freq='2D', name='Duration')

# Create DataFrame with TimeDeltaIndex
df = pd.DataFrame({'Tasks': ['Design', 'Deployment', 'Validation'], 'Status': ['Done', 'In Progress', 'Pending']},
                  index=timedelta_inx)

# Display the DataFrame
# print("Input DataFrame:\n", df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)
