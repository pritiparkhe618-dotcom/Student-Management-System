students = []

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    students.append([roll, name])
    print("Student Added!")

def view_students():
    for s in students:
        print("Roll No:", s[0], "Name:", s[1])

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid Choice")
