import pandas as pd


# Create PeriodIndex using range
period_inx = pd.period_range('2025', periods=3, freq='D', name='Periods')

# Create DataFrame with PeriodIndex
df = pd.DataFrame({'Tasks': ['Design', 'Deployment', 'Validation'], 'Status': ['Done', 'In Progress', 'Pending']},
                  index=period_inx)

# Display the DataFrame
# print("Input DataFrame:\n", df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)