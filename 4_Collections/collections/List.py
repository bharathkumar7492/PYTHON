# Collections = a single variable use to store multiple values
from idlelib.squeezer import count_lines_with_wrapping

# list = [] ordered and changeable , Allow duplicates, can modify,add & remove
# -----------------------------------------------------------------------------------------------------

fruit = ["apple", "mango", "banana", "orange"]

# print(fruit)

# ==================   index[si,ei,stepvalue]   =============

# print(fruit[3])
# print(fruit[1:4])
# print(fruit[::])
# print(fruit[::2])          //stepvalue
# print(fruit[::-1])

# for i in fruit:
#     print(i)

                            # >>>>> to get methods <<<<<
# print(dir(fruit))

                            # >>>> to get details about the methods <<<<
# print(help(fruit))

print(len(fruit))

print("apple" in fruit)

# fruit[1] = "pineapple"
# print(fruit)

# fruit.append("rose")
#
# fruit.remove("rose")
#
# fruit.insert(1,"red")

# fruit.sort()            ''' arrange value alphabet order then reverse'''
#
# fruit.reverse()

print(fruit.index("orange"))

print(fruit.count("banana"))

# print(fruit)

a = [1,2,3]
b = [4,5,6,7]

a.extend(b)
print(a)
