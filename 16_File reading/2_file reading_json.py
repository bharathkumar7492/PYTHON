# Python reading files (.txt, ".json", .csv)

import json

file_path = "C:\\Users\\HP\\Desktop\\DC_output.json"

try:
    with open(file= file_path, mode= "r") as file:
        content = json.load(file)
        print(content)
        # print(content["Name"])

except FileNotFoundError:
    print("That file was not found!!")

except PermissionError:
    print("You do not have permission to read this file!!")