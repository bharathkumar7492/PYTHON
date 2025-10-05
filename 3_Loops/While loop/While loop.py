# whileloop = execute some code while some condition is true.
from Utube import count

# name = input("enter your name :")

# if name=="":
#     print("you didn't enter your name")
# else:
#     print(f"Hello {name}")

# while name == "":
#     print("you didn't enter your name")
#                                                       //in this state don't have any chance to escap
# print(f"hello {name}")

# while name == "":
#     print("you didn't enter your name")
#     name = input("enter your name :")
#                                                         # //so here we give strategy to escap
# print(f"hello {name}")

# age = int(input("Enter your age:"))
# while age < 0:
#     print("age does not negative num")
#     age = int(input("Enter your age:"))
# print(f"you're {age} years old")



# food = input("Enter a food you like (q to quit):")
#
# while food != "q":
#     print(f"You like {food}")
#     food = input("Enter a  another food you like (q to quit):")
# print("bye bye..")


# num = int(input("Enter a number b/w 1-10 :"))
#
# while num < 1 or num > 10:
#     print(f"{num} is invalid")
#     num = int(input("Enter a number b/w 1-10"))
#
# print(f"your number is {num}")
#---------------------------------------------------------
# wpf print 1-10
# count = 0
# while count <= 10:
#     print(count)
#     count = count + 1
# -----------------------------------------------

# wpf print 10-1

# num = 10
# while num >=1:
#     print(num)
#     num = num - 1
# ---------------------------

# wpf find factorial of 5

# i=5
# fact = 1
# while (i>0):
#     fact=fact*i
#     i=i-1
# print(fact)
# -----------------------------------

                            # >>>>> python compound intrest calculator <<<<<

 # formula: A = P(1+r/n)power t     A-final amount,P-initial principle balance,r-intrest rate,t-no of time period

principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = int(input("Enter the principle amount:"))
    if principle <=0:
        print("Principle can not be less or equal to zero..")

while rate <= 0:
    rate = int(input("Enter the interest rate:"))
    if rate <=0:
        print("Interest rate can not be less or equal to zero..")

while time <= 0:
    time = int(input("Enter the time in years:"))
    if time <=0:
        print("Time can not be less or equal to zero..")

total = principle * pow(( 1 + rate/100),time)

print(f"Balance after {time} year/s : Rs {total:.2f}")
