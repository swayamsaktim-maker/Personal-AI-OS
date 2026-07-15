print("="*10,"student management system","="*10)
students =[]

def add_student():
    student = {
    "name": input("enter student name:"),
    "roll": int(input("enter roll number:")),
    "mark": float(input("enter mark:"))
    }
    students.append(student)

def search_student():
    name = input("enter student name: ")
    for student in students:
        if student["name"] == name:
            print(student)

def display_student():
    for student in students:
        print(student)

def remove_student():
    roll = int(input("entetr student roll number:"))
    for student in students:
        if student["roll"] == roll:
            students.remove(student)

def average_mark():
    if len(students) == 0:
        print("No students available.")
    return

    total = 0
    for student in students:
        total += student["mark"]
    average = total/len(students)
    print(average)

while True:
    print("1.add student")
    print("2.search student")
    print("3.display student")
    print("4.remove student")
    print("5.average mark")
    print("6.exit")

    choice = int(input("enter your choice:"))

    if choice == 1:
        add_student()

    elif choice == 2:
        search_student()

    elif choice == 3:
        display_student()

    elif choice == 4:
        remove_student()

    elif choice == 5:
        average_mark()

    elif choice == 6:
       break

    else:
        print("invalid")   


