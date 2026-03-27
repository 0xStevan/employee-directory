import json
import os

FILENAME = "employees.json"

class Employee:
    def __init__(self, name, department, role, email):
        self.name = name
        self.department = department
        self.role = role
        self.email = email
    def to_dict(self):
        return{
            "name": self.name,
            "department": self.department,
            "role": self.role,
            "email": self.email
        }
    
    @classmethod
    def from_dict(cls, data):
        return cls (data["name"], data["department"], data["role"], data["email"])
    
def load_employees():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            data = json.load(f)
            return [Employee.from_dict(e) for e in data]
    return []
    
def save_employees(employees):
    with open(FILENAME, "w") as f:
        json.dump([e.to_dict() for e in employees], f)

def add_employee(employees):
    print("\n--- Add New Employee ---")
    name = input("Name: ")
    department = input("Department: ")
    role = input("Role: ")
    email = input("Email: ")
    employee = Employee(name, department, role, email)
    employees.append(employee)
    save_employees(employees)
    print(f"{name} added successfully!")

def list_employees(employees):
    if len(employees) == 0:
        print("No employees found.")
        return
    print("\n--- Employee Directory ---")
    for i, e in enumerate(employees, 1):
        print(f"{i}. {e.name} | {e.department} | {e.role} | {e.email}")

def search_employee(employees):
    query = input("Search by name or department: ").lower()
    results = [e for e in employees if query in e.name.lower() or query in e.department.lower()]
    if len(results) == 0:
        print("No matches found.")
        return
    print("\n--- Search Results ---")
    for e in results:
        print(f"{e.name} | {e.department} | {e.role} | {e.email}")

def remove_employee(employees):
    list_employees(employees)
    if len(employees) == 0:
        return
    num = int(input("Enter employee number to remove:" ))
    if 1 <= num <= len(employees):
        removed = employees.pop(num - 1)
        save_employees(employees)
        print(f"{removed.name} removed successfully!")
    else:
        print("Invalid number.")

def main():
    employees = load_employees()
    while True:
        print("\n--- Dataflow Inc. Employee Directory ---")
        print("1. Add employee")
        print("2. List employees")
        print("3. Search employee")
        print("4. Remove employee")
        print("5. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            add_employee(employees)
        elif choice == "2":
            list_employees(employees)
        elif choice == "3":
            search_employee(employees)
        elif choice == "4":
            remove_employee(employees)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option, try again.")

if __name__ == "__main__":
    main()