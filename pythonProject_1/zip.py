names = ("Pronay", "Debu", "Lebu", "Pronay")
comp = ("TCS", "Wipro", "CTS", "TCS")

zipped = zip(names, comp)

print(zipped)

zip_list = list(zip(names, comp))
zip_tup = tuple(zip(names, comp))
zip_set = set(zip(names, comp))
zip_dict = dict(zip(names, comp))

print(zip_list)
print(zip_tup)
print(zip_set)
print(zip_dict)