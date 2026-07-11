students = []


def create_student():
    name = input("Enter Student Name: ")
    students.append(name)
    print("Student Added Successfully")


def read_students():
    print("\nStudent List")
    if not students:
        print("No Students Found")
    else:
        for index, student in enumerate(students, start=1):
            print(f"{index}. {student}")


def update_student():
    read_students()

    if students:
        index = int(input("Enter Student Number to Update: ")) - 1

        if 0 <= index < len(students):
            new_name = input("Enter New Name: ")
            students[index] = new_name
            print("Student Updated")
        else:
            print("Invalid Student Number")


def delete_student():
    read_students()
    

    if students:
        index = int(input("Enter Student Number to Delete: ")) - 1

        if 0 <= index < len(students):
            students.pop(index)
            print("Student Deleted")
        else:
            print("Invalid Student Number")


while True:

    print("""
======== Student CRUD ========

1.Create Student
2.View Students
3.Update Student
4.Delete Student
5.Exit

==============================
""")

    choice = input("Enter Choice: ")

    if choice == "1":
        create_student()

    elif choice == "2":
        read_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank You")
        break

    else:
        print("Invalid Choice")