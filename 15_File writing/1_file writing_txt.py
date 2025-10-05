# Python writing file (".txt", .json, .csv)
# "w" - for writing in file| "x" - for identify file already exists | "a" - append


txt_data = "I love coding"

# file_path = "output.txt"
# '''will create "output.txt" in this directory'''
#
# with open(file= file_path, mode= "w") as file:                      # "w" - for writing in file
#     file.write(txt_data)
#     print(f"txt file {file_path} was created")




'''Will create "output.txt" file in desktop'''

# file2_path = "C:\\Users\\HP\\Desktop\\output2.txt"
#
# with open(file= file2_path, mode= "w") as file:
#     file.write(txt_data)
#     print(f"txt file '{file2_path}' was created")

# ----------------------------------------


file2_path = "C:\\Users\\HP\\Desktop\\output2.txt"                   # "x" - for identify file already exists
                                                             #file is already there so i use try& exception
# try:
#     with open(file=file2_path, mode= "x") as file:
#         file.write(txt_data)
#         print(f"txt file '{file2_path}' was created")
#
# except FileExistsError:
#     print("That file already exists!")



# try:
#     with open(file= file2_path, mode= "a") as file:                         # "a" - append
#         file.write("\n" + txt_data)
#         print(f"txt file '{file2_path}' was created")
#
# except FileExistsError:
#     print("That file already exists!!")

# --------------------------------

mc_char = ["Iron man", "Spider man", "Thor", "Hulk", "Dr Strange"]
mc_file = "C:\\Users\\HP\\Desktop\\mc_char.txt"

try:
    with open(file=mc_file, mode="w") as file:
        for i in mc_char:
            file.write(i + "\n")
        print(f"mc file '{mc_file}' was created")

except FileExistsError:
    print("That file already exists!!")

