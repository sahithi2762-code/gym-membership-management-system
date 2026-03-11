import csv

file = "gym_members.csv"


def add_member():
    member_id = input("Enter Member ID: ")
    name = input("Enter Name: ")
    age = input("Enter Age: ")
    plan = input("Enter Membership Plan: ")
    joining_date = input("Enter Joining Date: ")
    fee = input("Enter Fee: ")

    with open(file, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([member_id, name, age, plan, joining_date, fee])

    print("Member added successfully")


def view_members():
    with open(file, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)


def search_member():
    search_id = input("Enter Member ID to search: ")

    with open(file, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            if row[0] == search_id:
                print("Member Found:", row)
                return

    print("Member not found")


def update_member():
    member_id = input("Enter Member ID to update: ")
    rows = []

    with open(file, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            if row[0] == member_id:
                print("Enter new details")
                name = input("Name: ")
                age = input("Age: ")
                plan = input("Plan: ")
                joining_date = input("Joining Date: ")
                fee = input("Fee: ")

                rows.append([member_id, name, age, plan, joining_date, fee])
            else:
                rows.append(row)

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("Member updated successfully")


def delete_member():
    member_id = input("Enter Member ID to delete: ")
    rows = []

    with open(file, "r") as f:
        reader = csv.reader(f)

        for row in reader:
            if row[0] != member_id:
                rows.append(row)

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(rows)

    print("Member deleted successfully")


def menu():
    while True:
        print("\nGYM MEMBERSHIP MANAGEMENT SYSTEM")
        print("1. Add Member")
        print("2. View Members")
        print("3. Search Member")
        print("4. Update Member")
        print("5. Delete Member")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_member()

        elif choice == "2":
            view_members()

        elif choice == "3":
            search_member()

        elif choice == "4":
            update_member()

        elif choice == "5":
            delete_member()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice")


menu()