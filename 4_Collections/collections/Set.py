# Set = {} unordered and immutable , but can  add/remove can't modify, No duplicates

#-----------------------------------------------------------------------------------
colors = {"red", "blue", "green", "yellow", "purple"}
# print(dir(colors))
# print(help(colors))

# print(len(colors))
#
# print("purple" in colors)

# methods

colors.add("rose")
print(colors)

colors.remove("red")
print(colors)

colors.pop()
'''pop will remove element which is 1st'''
print(colors)

colors.clear()
print(colors)