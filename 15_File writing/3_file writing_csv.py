# Python writing file(.txt,.json,".csv")

import csv
from os import write

employees = [["Name", "Age", "Job"],
             ["Iron man", 40, "Scientist"],
             ["Captain America", 2000, "Army"],
             ["Spider man", 27, "Camara man"],
             ["Thor", 4000, "God"]
             ]

file_path = "C:\\Users\\HP\\Desktop\\heroes_output.csv"

try:
    with open(file=file_path, mode="w", newline="") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
        print(f"csv file {file_path} was created")

except FileExistsError:
    print("That file already exists!!!")