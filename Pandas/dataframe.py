import pandas as pd


data = {'Name': ['Steve', 'Lia', 'Vin', 'Katie'],
        'Age': [32, 28, 45, 38],
        'Gender': ['Male', 'Female', 'Male', 'Female'],
        'Rating': [3.45, 4.6, 3.9, 2.78]}

df = pd.DataFrame(data)

print("Printing the whole DataFrame\n", df)

print("\nPrinting a Series(Name) from the DataFrame\n", df['Name'])

print("\nPrinting a Series(Age) from the DataFrame\n", df['Age'])
