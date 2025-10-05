# User define / Custom exception = A exception create by user own.
#                                  To create custom exception we need to use 'raise' keyword.

class AgeError(Exception):
    pass
''' Here i create own error message'''

def eligible_age(age):
    if age >= 18:
        print("You are eligible..")
    else:
        raise AgeError("not eligible")

eligible_age(int(input("Enter your age : ")))


# try:
#     eligible_age(int(input("Enter your age : ")))
#
# except AgeError:
#     print(" Age must have been 18 or more then")
