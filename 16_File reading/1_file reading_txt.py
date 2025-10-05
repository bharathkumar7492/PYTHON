# Python reading files (".txt", .json, .csv)


file_path = "C:\\Users\\HP\\Desktop\\mc_char.txt"

try:
    with open(file= file_path, mode="r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("That file was not found!!")

except PermissionError:
    print("You do not have permission to read this file!!")