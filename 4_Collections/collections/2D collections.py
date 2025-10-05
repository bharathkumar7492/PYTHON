# fruits = ["apple", "mango", "orange", "lemon"]
# vegetables = ["tomato","carrot","onion"]
# meats = ["chicken", "fish", "beef"]
#
# groceries = [fruits, vegetables, meats]

# how to access elements

# print(groceries)
# print(groceries[1])
# print(groceries[0])
# print(groceries[0][1])
# print(groceries[1][1])

# for collection in groceries:
#     for food in collection:
#         print(food,end=" ")
#     print()

# --------------------------------------------


num_pad = ((1, 2, 3),
           (4, 5, 6),
           (7 , 8, 9),
           ("*", 0, '#'))

for i in num_pad:
    for j in i:
        print(j, end=" ")
    print()