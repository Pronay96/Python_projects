import pandas as pd


data = {
    "Name": ["Tom", "James", "Ricky", "Vin", "Steve", "Smith", "Jack"],
    "Age": [25, 26, 25, 23, 30, 29, 23],
    "Rating": [4.23, 3.24, 3.98, 2.56, 3.20, 4.6, 3.8]
}
# Creating a DataFrame
df = pd.DataFrame(data, index=['a', 'b', 'c', 'd', 'e', 'f', 'g'])

print("Original DataFrame:\n", df)

filter_array = df['Rating'] > 3.5
print("\nBoolean Array\n", filter_array)

print("\nFiltered Dataframe\n", df.loc[filter_array])