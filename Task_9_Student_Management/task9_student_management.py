students = [
    {"name": "Ajay", "roll": "101", "marks": "85"},
    {"name": "Rahul", "roll": "102", "marks": "90"},
    {"name": "Sohan", "roll": "103", "marks": "75"},
    {"name": "Govind", "roll": "104", "marks": "80"},
    {"name": "Ankur", "roll": "105", "marks": "70"}
]

while True:
    print("\n--- Student Record Management System ---")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. Delete Student Record")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        name = input("Enter Student Name: ")
        roll = input("Enter Roll Number: ")
        marks = input("Enter Marks: ")
        student = {"name": name, "roll": roll, "marks": marks}
        students.append(student)
        print("Student added successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No records found.")
        else:
            print("\n--- All Student Records ---")
            for s in students:
                print(f"Name: {s['name']} | Roll: {s['roll']} | Marks: {s['marks']}")

    elif choice == "3":
        search_name = input("Enter name to search: ")
        found = False
        for s in students:
            if s["name"].lower() == search_name.lower():
                print(f"Found -> Name: {s['name']} | Roll: {s['roll']} | Marks: {s['marks']}")
                found = True
                break
        if not found:
            print("Student not found.")

    elif choice == "4":
        del_name = input("Enter name to delete: ")
        found = False
        for s in students:
            if s["name"].lower() == del_name.lower():
                students.remove(s)
                print("Student record deleted successfully!")
                found = True
                break
        if not found:
            print("Student not found.")

    elif choice == "5":
        print("Exiting program. Thank you!")
        break

    else:
        print("Invalid choice! Please enter 1 to 5.")