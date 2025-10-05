# for loop = execute a block of code some fixed number of time .
#                 we can iterate over a range , string , sequence ...etc..


                        # reversed()

# for i in reversed(range (1,11)):
#     print(i)



#         // for==> jumpstate(start,end, jumpstate)

# for i in range (1,11,2):
#     print(i)

#               // reversed order
#                                    //(11,10,9,8,7,6,5,4,3,2,1) / that "-1 " helps jump from reverse
# for i in range (11, 0, -1):
#     print(i)

# for i in "bharath kumar":
#     print(i)

#       ====================  if/else in loops  ===============================


for i in range (1,21):

    if i == 14:
        break
    else:
        print(i)