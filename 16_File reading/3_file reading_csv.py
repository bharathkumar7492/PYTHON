# Python reading files (.txt, .json, ".csv")

import csv

file_path = "C:\\Users\\HP\\Desktop\\heroes_output.csv"

try:
    with open(file= file_path, mode= "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
            # print(line[0])
            # print(line[1])

except FileNotFoundError:
    print("That file was not found!!")

except PermissionError:
    print("You do not have permission to read this file!!")