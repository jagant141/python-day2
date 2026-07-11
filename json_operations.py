import json

student = {
    "name": "jhonny",
    "roll_no": 101,
    "department": "CSE",
    "marks": 91
}

filename = "student.json"


with open(filename, "w") as file:
    json.dump(student, file, indent=4)

print("Data Written Successfully")


with open(filename, "r") as file:
    data = json.load(file)

print("\nStudent Details")
print("-----------------------")

for key, value in data.items():
    print(f"{key} : {value}")   