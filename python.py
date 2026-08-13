students = {}

def add_student():
    name = input("Enter student name: ")

    if name in students:
        print("Student already exists.")
        return

    try:
        mark = float(input("Enter student mark: "))
        students[name] = mark
        print("Student added successfully.")
    except ValueError:
        print("Invalid mark.")

def view_students():
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for name, mark in students.items():
        print(f"{name}: {mark}")

def search_student():
    name = input("Enter student name to search: ")

    if name in students:
        print(f"{name}: {students[name]}")
    else:
        print("Student not found.")

def calculate_average():
    if not students:
        print("No student data available.")
        return

    average = sum(students.values()) / len(students)
    print(f"Average Score: {average:.2f}")

def highest_score():
    if not students:
        print("No student data available.")
        return

    name = max(students, key=students.get)
    print(f"Highest Score: {name} - {students[name]}")

def lowest_score():
    if not students:
        print("No student data available.")
        return

    name = min(students, key=students.get)
    print(f"Lowest Score: {name} - {students[name]}")

# Main Program
print("=" * 35)
print("   STUDENT MANAGEMENT SYSTEM")
print("=" * 35)

while True:
    print("\nMenu")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Calculate Average")
    print("5. Highest Score")
    print("6. Lowest Score")
    print("7. Exit")

    choice = input("\nChoose an option (1-7): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_average()

    elif choice == "5":
        highest_score()

    elif choice == "6":
        lowest_score()

    elif choice == "7":
        print("\nThank you for using the Student Management System.")
        break

    else:
        print("Invalid choice. Please try again.")