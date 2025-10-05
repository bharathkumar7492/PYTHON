# Exception = An event that interrupts the flow of a program / Handling un except error during execution
#             (ZeroDivisionError, TypeError, ValueError)
#             1) try, 2) except, 3) finally


# 1/0               # ZeroDivisionError: division by zero
# 1 + "1"           # TypeError: unsupported operand type(s) for +: 'int' and 'str'
# int("bharath")    # ValueError: invalid literal for int() with base 10: 'bharath'

try:
    number = int(input("Enter number :"))
    print(1 / number)

except ZeroDivisionError:
    print("you can't divide by zero !!!")

except ValueError:
    print("Enter only number!!")

except Exception:
    print("Something went wrong!!")

finally:
    print("Do some cleanup here")
