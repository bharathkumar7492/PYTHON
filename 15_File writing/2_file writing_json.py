#  Python writing file (.txt, ".json", .csv)

import json

employee = {
    "Name" : "Batman",
    "Age" : 30,
    "Job" : "Business"
}

file_path = "C:\\Users\\HP\\Desktop\\DC_output.json"

try:
    with open(file=file_path, mode= "w") as file:
        json.dump(employee, file, indent=3)                                # dump() - will convert dictionary into json
        print(f"json file '{file_path}' was created")

except FileExistsError:
    print("That file already exists!!")