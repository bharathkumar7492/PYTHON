# Dictionary = a collection of {key:value} paris . ordered and changeable. no duplicates
# ------------------------------------------------------------------------------------------

capitals = {"USA": "Washington",
            "India": "New delhi",
            "china": "Beijing",
            "Russia": "Moscow"}

# print(dir(capitals))
# print(help(capitals))

# print(capitals.get("USA"))
# print(capitals.get("India"))
# print(capitals.get("Japan"))
#
# if capitals.get("India"):
#     print("That capital exists")
# else:
#     print("that capital doesn't exist")

'''Update method'''
capitals.update({"Germany": "Berlin"})

'''pop()'''
# capitals.pop("USA")
# capitals.popitem()
                                    # '''remove latest item'''     -popitem()
'''clear()'''
# capitals.clear()
# print(capitals)

'''keys method'''

keys = capitals.keys()
print(keys)

'''values method'''

values = capitals.values()
print(values)

'''items methods'''

items = capitals.items()
print(items)
for keys, values in capitals.items():
    print(f"{keys}: {values}")
