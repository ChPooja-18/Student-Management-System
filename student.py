
import json

def load_students():
    try:
        with open("students.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


students = load_students()


def add_student():
    student_id = input("Enter Student ID: ")

    for s in students:
        if s["id"] == student_id:
            print("Student ID already exists!")
            return

    name = input("Enter Student Name: ")
    marks = float(input("Enter Marks: "))

    student = {
        "id": student_id,
        "name": name,
        "marks": marks
    }

    students.append(student)
    save_students()
    print("Student added successfully!")


def view_students():
    if not students:
        print("No student records found.")
    else:
        print("\nID\tName\tMarks")
        for s in students:
            print(s["id"], s["name"], s["marks"])


def search_student():
    student_id = input("Enter Student ID: ")

    for s in students:
        if s["id"] == student_id:
            print("Student Found!")
            print("Name:", s["name"])
            print("Marks:", s["marks"])
            return

    print("Student not found.")


def update_student():
    student_id = input("Enter Student ID to update: ")

    for s in students:
        if s["id"] == student_id:
            s["name"] = input("Enter New Name: ")
            s["marks"] = float(input("Enter New Marks: "))
            save_students()
            print("Student updated successfully!")
            return

    print("Student not found.")


def delete_student():
    student_id = input("Enter Student ID to delete: ")

    for s in students:
        if s["id"] == student_id:
            students.remove(s)
            save_students()
            print("Student deleted successfully!")
            return

    print("Student not found.")


def calculate_average():
    if not students:
        print("No student records available.")
    else:
        total = sum(s["marks"] for s in students)
        average = total / len(students)
        print("Average Marks:", average)


while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        calculate_average()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
