# return = statement will stop the execution of function and value returned to function caller

# def add(a,b):
#     c = a+b
#     return  c
#
# def sub(a,b):
#     c= a+b
#     return c
#
# def divi(a,b):
#     c= a+b
#     return c
#
# def mult(a,b):
#     c= a+b
#     return c
#
# print(add(2,3))
# print(sub(10,20))
# print(mult(2,3))
# print(divi(10,2))


def create_name(first, last):
    firstname = first.capitalize()
    lastname = last.capitalize()
    return firstname + " " + lastname

# print(create_name("robert","johny"))
full_name = create_name("bharath", "kumar")
print(full_name)
