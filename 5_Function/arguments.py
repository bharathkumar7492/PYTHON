''' default argument = a default value for certain parameters
                     default is uesd when that argument is omitted make a functions more
                     flexible, reduces as of arguments
                     1. positional, 2. DEFAULT, 3.keyword, 4.arbitary'''
from tokenize import endpats

# ----------------------------------------------------------------------------------------------------

'''                                >> 2) DEFAULT <<'                                 '''

# def net_price(price, discount, tax):
#     return price * (1 - discount) * (1 + tax)
# print(net_price(450,0,3))
# print(net_price(350))
'''Manditary we have to matches no of parameters with arguments '''
'''TypeError: net_price() missing 2 required positional arguments: 'discount' and 'tax' '''

                            # make default

# def net_price(price, discount=0, tax=0.5):
#     return price * (1 - discount) * (1 + tax)
# # print(net_price(350))
# # print(net_price(2000,2))
# print(net_price(3000,0,0))


'''CREATE COUNTER TIMER'''
import time

# def count(start=0, end):
#     for i in range(start, end):
#         print(i)
#         time.sleep(1)
#     print("TIME UP! 🔊")
# count(10)
'''SyntaxError: parameter without a default follows parameter with a default'''
'''we can't give default parameter before non default parameter, must give POSITIONAL ARGUMENT 1ST then give then DEFAULT'''

# def count(end, start=0):
#     for i in range(start, end):
#         print(i)
#         time.sleep(1)
#     print("TIME UP! 🔊")
# count(10)

# --------------------------------------------------------------------------------------------------------------

'''                              >> 3) KEYWORD ARGUMENT <<                                          '''

''' keyword argument = an argument passed by an identifier(key=values)helps  with readablility
                   and order of argumrnt doesn't matter
                   1. positional, 2. DEFAULT, 3.keyword, 4.arbitrary'''

# def greet(greeting, title, first, last):
#     print(f"{greeting} {title} {first} {last}")
#
# greet("Hello", "Mr", "Scott", "adam")
# '''o/p- Hello Mr Scott adam'''
#
# greet("Mr", "adam", "Helo..", "Scott")
# '''o/p-'mr adam helo scott//  like this values pass based on parameter order, so we use keyword'''
#
# greet(title="Mr",last="adam", greeting="Hello..", first="Scott")

# def get_phone(country, area, first, last):
#     print(f"{country}-{area}-{first}-{last}")
#
# phone_num = get_phone(country= 91,area=44, first=97247, last=78763)
# print(phone_num)

# -------------------------------------------------------------------------------------------------------------

'''                             >>> ARBITRARY <<<                                           '''

''' *args = allow you to pass multiple non-key arguments
    *kwargs = allow you to pass multiple keyword-argument
                * unpacking operator
             1. positional, 2. DEFAULT, 3.keyword, 4.arbitrary '''

'''                             >>>    *args     <<<                                                 '''

# def add(a,b):
#     return a + b
# print(add(2,4,5))
'''normally we can't pass 3 argument values for 2 parameter, so we use *args'''

# def add(*args):
#     total = 0
#     for i in args:
#         total += i
#     return total
# print(add(5,5,5,5))

# def add(*num):
#     total = 0
#     for i in num:
#         total += i
#     return total
# print(add(5,5,5,5))

'''type of args is tuple'''
# def name(*args):
#     print(type(args))
#     for i in args:
#         print(i,end=" ")
# name("bharath","kumar", "ravi")

# ------------------------------------------------------------

'''                             >>>    **kwargs     <<<                                                 '''

# def print_address(**kwargs):
#     # print(type(kwargs))     '''<class 'dict'>'''
#     for key in kwargs.keys():
#         print(key)
# print_address(street = "23 vanniyar st.",
#               city = "chennai",
#               state = "india",
#               pin = "600034")
#
# def print_address(**kwargs):
#     for value in kwargs.values():
#         print(value)
# print_address(street = "23 vanniyar st.",
#               city = "chennai",
#               state = "india",
#               pin = "600034")

# def food_price(**kwarg):
#     for key, value in kwarg.items():
#         print(f"{key} : {value}")
# food_price(dosa=20,
#            idly=10,
#            parotta = 30,
#            tea = 12,
#            coffee = 15)

'''         use both *args & **kwargs       
'''

'''whenever use both same at time , *args should be use before **kwargs, else: error  '''

def shipping_label(*args,**kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    if "apt" in kwargs:
        print(f"{kwargs.get("street")} {kwargs.get("apt")}")
    else:
        print(f"{kwargs.get("street")}")
              
    print(f"{kwargs.get("city")} {kwargs.get("state")} {kwargs.get("pin")}")
shipping_label("Mr", "Elon", "musk",
               street = "233 fake st.",
               apt = "#98",
               city = "Chennai",
               state = "Tamil nadu",
               pin = 600023)

