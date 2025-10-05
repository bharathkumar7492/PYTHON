# Function = is a block of code used to perform specific task.

# def happy_birthday():
#     print("happy birthday to you  ")
#
# happy_birthday()


'''Parameter & argument'''

# def happy_birthday(name, age):
#     print(f"happy birthday to you {name} ")
#     print(f"you are {age} old")
#
# happy_birthday("bharath", 23)
# happy_birthday("scott",44)

#
# def bill(name, amount, duedate):
#     print(f"Hello {name}")
#     print(f"Your bill is Rs {amount} and due is {duedate}")
#
# bill("bharath", 20000,"01/02/2025")


def findevenorodd(a):
    if a%2 == 0:
        print("Even")
    else:
        print("Odd")
findevenorodd(int(input("enter num:")))

def findevenorodd():
    a = int(input("enter num2:"))
    if a%2 == 0:
        print("Even")
    else:
        print("Odd")
findevenorodd()