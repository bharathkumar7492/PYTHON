# iterables = An object/collection that can return its elements one at a time,
#                 allowing it to be iterated over in a loop

'''list[]'''
# numbers = [1,2,3,4,5]
#
# for number in (numbers):
#     print(number)

# for item in reversed(numbers):
#     print(item, end=" - ")

'''tuple()'''

# numbers = (1,2,3,4,5)
#
# for number in (numbers):
#     print(number)

'''set{}'''

# fruits = {"apple", "orange", "mango", "banana"}
# for fruit in fruits:
#     print(fruit)


# fruits = {"apple", "orange", "mango", "banana"}
# for fruit in reversed(fruits):
#     print(fruit)
'''TypeError: 'set' object is not reversible'''

'''string'''

# a = "bharath kumar"
# for i in a:
#     print(i, end=" ")


'''Dictionary{k:v}'''

myDictionary = {"A": 1, "B": 2,"C": 3, "D": 4}

# for key  in myDictionary:
#     print(key)

'''if need values'''
# for value in myDictionary.values():
#     print(value)

'''for both'''
for key, value in myDictionary.items():
    print(f"{key}:{value}")