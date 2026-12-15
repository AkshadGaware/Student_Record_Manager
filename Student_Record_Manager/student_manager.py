# Student and Task Record Manager

students = []


def add_record():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")
    task = input("Enter assigned task: ")
    status = "Pending"

    record = {}
    record["name"] = name
    record["roll"] = roll
    record["task"] = task
    record["status"] = status

    students.append(record)
    print("Record added successfully!")


def view_records():
    if len(students) == 0:
        print("No records found.")
    else:
        print("\n--- All Student Records ---")
        for s in students:
            print("Name:", s["name"])
            print("Roll No:", s["roll"])
            print("Task:", s["task"])
            print("Status:", s["status"])
            print("---------------------------")


def search_record():
    search_roll = input("Enter roll number to search: ")
    found = False

    for s in students:
        if s["roll"] == search_roll:
            print("\nRecord Found:")
            print("Name:", s["name"])
            print("Task:", s["task"])
            print("Status:", s["status"])
            found = True

    if found == False:
        print("Student not found.")


def update_status():
    search_roll = input("Enter roll number to update status: ")
    found = False

    for s in students:
        if s["roll"] == search_roll:
            new_status = input("Enter new status (Pending / Completed): ")
            s["status"] = new_status
            print("Status updated!")
            found = True

    if found == False:
        print("Student not found.")


while True:
    print("\n1. Add Student Task")
    print("2. View All Records")
    print("3. Search by Roll Number")
    print("4. Update Task Status")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_record()
    elif choice == "2":
        view_records()
    elif choice == "3":
        search_record()
    elif choice == "4":
        update_status()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please try again.")