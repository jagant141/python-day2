filename = "sample.txt"

try:
    with open(filename, "r") as file:
        print("\nFile Content:\n")
        print(file.read())
except FileNotFoundError:
    print("File does not exist.")