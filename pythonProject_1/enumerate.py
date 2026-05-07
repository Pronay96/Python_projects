my_list = ['apple', 'banana', 'kiwi', 'mango', 'coconut']

# Basic usage with default start (0)
for index, value in enumerate(my_list):
    print(f"Position:{index} Item: {value}")

print()

# Usage with a custom start value (5)
for index, value in enumerate(my_list, 5):
    print(f"Position:{index} Item: {value}")
