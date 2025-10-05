# Python file detection
# file path's = 1) Relative , 2) Absolut

import os

# file_path = "test.txt"                          # the location 'test.txt' exists
# # file_path = "test.pdf"                          # That location doesn't exist
#
# if os.path.exists(file_path):
#     print(f"The location '{file_path}' exists")
# else:
#     print("That location doesn't exist")




# # file2_path = "test2.txt"                                # That location doesn't exist
# ''' Bcaz the file inside directory, to access inside file use `directory name / file name ` '''
#
# file2_path = "stuff/test2.text"
#
# if os.path.exists(file2_path):
#     print(f"the location '{file2_path}' exists")
# else:
#     print("That location doesn't exist")





''' >> Detect a file from desktop <<'''

'''copy this from 'C:/Users/HP/Desktop/' select file > right click > property'''

# file3_path = "C:/Users/HP/Desktop/test3.txt"                #The location 'C:/Users/HP/Desktop/test3.txt' exists
#
# # file3_path = "C:/Users/HP/Desktop/test3.pdf"                    # That location doesn't exist
#
# if os.path.exists(file3_path):
#     print(f"The location '{file3_path}' exists")
#
#     if os.path.isfile(file3_path):
#         print("That is a file")
#
# else:
#     print("That location doesn't exist")





'''for desktop folder/directory'''
file4_path = "C:/Users/HP/Desktop/test4"

if os.path.exists(file4_path):
    print(f"That location '{file4_path}' exists")

    if os.path.isfile(file4_path):
        print("That is a file..")
    elif os.path.isdir(file4_path):
        print("That is a directory..")
else:
    print("That location exist")