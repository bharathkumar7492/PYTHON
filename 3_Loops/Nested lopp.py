# Nested loop = a loop within another loop ( outer loop , inner loop).


# // to write a loop output in same line ====> end = "" / " "

# for i in range(1,11):
#     print(i, end = " ")

# for i in range(1,11):
#     print(i, end = "-")

# for i in range (1,4):
#     for j in range(1,11):
#         print(j, end = "")
#     print()

# rows = int(input("Enter the no of Rows:"))
# columns = int(input("Enter the no of Columns:"))
# symbols = input("Enter the Symbol:")
#
# for i in range(rows):
#     for j in range(columns):
#         print(symbols,end="")
#     print()

# week = int(input("Enter the no of  Weeks:"))
# day =  "Monday","Tuesday", "Wednesday", "Thurseday", "Friday", "Saturday", "Sunday"
#
# for i in range (week):
#     print("Week --",i)
#     for j in (day):
#         print(j)
#     print()

# for i in range (1,6):
#     # print("*")
#     for j in range (1,i+1):
#         print(j, end="")
#     print()