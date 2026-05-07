import pandas as pd


# Generate some data for DataFrame
data = {'Name': ['Steve', 'Lia', 'Vin', 'Katie'],
        'Age': [32, 28, 45, 38],
        'Gender': ['Male', 'Female', 'Male', 'Female'],
        'Rating': [3.45, 4.6, 3.9, 2.78]
        }

# Creating the DataFrame
df = pd.DataFrame(data)

# Assigning the name for the index
df.index.name = 'Id'

# Display the DataFrame
# print(df)
#
# print("\nData Frame Index Object Type:", df.index.dtype)
