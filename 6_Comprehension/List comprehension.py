# Comprehension = it is a elegant way to create
#                   1) List[] 2) Set{} 3) Dictionary{k:v}
# ------------------------------------------------------------------------------------------------------

'''List comprehension = A elegant way to create list in python
                        Compact & easier to read than traditional loops
                        [expression for variable_name in collection/range if condition] '''


# normal

# doubles = []
# for i in range(1,11):
#     doubles.append(i * 2)
# print(doubles)
# --------------------------

'''      formula = [expression for variable_name in collection/range]       &
                    [expression for variable_name in iterable if condition]     '''

# doubles = [i*2 for i in range(1,11)]
# print(doubles)
#
# triples = [i*3 for i in range(1,11)]
# print(triples)
#
# squares = [i * i for i in range(1,6)]
# print(squares)

# fruits = ["apple", "mango", "banana", "orange"]
# upperCase = [i.upper() for i in fruits]
# print(upperCase)

'''         formula =  [expression for variable_name in iterable if condition]      '''

# numbers = [1,2,6,8,3,-2,9,-5,-4,-1,5]
#
# positiveNum = [i for i in numbers if i>0]
# print(positiveNum)
#
# negativeNum = [i for i in numbers if i<0]
# print(negativeNum)
#
# evenNum = [i for i in numbers if i%2==0]
# print(evenNum)
#
# oddNum = [i for i in numbers if i%2!=0]
# print(oddNum)


grades = [87,65,90,96,34,56,77,89,33]

passingGrade = [i for i in grades if i>=60]
print(passingGrade)

failGrade = [i for i in grades if i<60]
print(failGrade)