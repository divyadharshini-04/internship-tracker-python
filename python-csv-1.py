import csv
import os
file_name = "internship.csv"
def create_file():
    if not os.path.exists(file_name):
        with open(file_name, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Company","Role","Status","Stipend","Deadline","Location","Mode","Applied Date","Result Date","Email","Notes"])
def add_internship():
    with open(file_name, "a", newline="") as f:
        writer = csv.writer(f)
        company = input("Company: ")
        role = input("Role: ")
        status = input("Status: ")
        stipend = input("Stipend: ")
        deadline = input("Deadline: ")
        location = input("Location: ")
        mode = input("Mode: ")
        applied = input("Applied Date: ")
        result = input("Result Date: ")
        email = input("Email: ")
        notes = input("Notes: ")
        writer.writerow([company, role, status, stipend, deadline, location, mode, applied, result, email, notes])
        print("✅ Added successfully")
def view_internships():
    with open(file_name, "r") as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)
def search_internship():
    name = input("Enter company name: ")
    with open(file_name, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if name.lower() in row["Company"].lower():
                print(row)

def update_status():
    rows = []
    name = input("Enter company to update: ")
    with open(file_name, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Company"].lower() == name.lower():
                row["Status"] = input("Enter new status: ")
            rows.append(row)
    with open(file_name, "w", newline="") as f:
        fieldnames = ["Company","Role","Status","Stipend","Deadline","Location","Mode","Applied Date","Result Date","Email","Notes"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    print("✅ Updated successfully")
def delete_internship():
    rows = []
    name = input("Enter company to delete: ")
    with open(file_name, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row["Company"].lower() != name.lower():
                rows.append(row)
    with open(file_name, "w", newline="") as f:
        fieldnames = ["Company","Role","Status","Stipend","Deadline","Location","Mode","Applied Date","Result Date","Email","Notes"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print("❌ Deleted successfully")
create_file()
while True:
    print("\n📊 Internship Tracker")
    print("1. Add")
    print("2. View")
    print("3. Search")
    print("4. Update Status")
    print("5. Delete")
    print("6. Exit")
    ch = input("Enter choice: ")
    if ch == '1':
        add_internship()
    elif ch == '2':
        view_internships()
    elif ch == '3':
        search_internship()
    elif ch == '4':
        update_status()
    elif ch == '5':
        delete_internship()
    elif ch == '6':
        break
    else:
        print("Invalid choice")
