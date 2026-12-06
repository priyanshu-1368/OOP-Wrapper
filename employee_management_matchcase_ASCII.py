class Person:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def display(self):
        print(f"|  Name                 : {self.name:<27}|")
        print(f"|  Age                  : {self.age:<27}|")

    def __del__(self):
        pass


class Employee(Person):
    def __init__(self, name="", age=0, employee_id=None, salary=0.0):
        super().__init__(name, age)
        self.__employee_id = employee_id
        self.__salary = float(salary)

    def get_employee_id(self):
        return self.__employee_id

    def set_employee_id(self, employee_id):
        if employee_id != "":
            self.__employee_id = employee_id
        else:
            print("[!] Invalid Employee ID! ID cannot be empty.")

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = float(salary)
        else:
            print("[!] Invalid Salary! Salary cannot be negative.")

    def display(self):
        super().display()
        print(f"|  Employee ID          : {str(self.__employee_id):<27}|")
        print(f"|  Salary               : ${self.__salary:<26.2f}|")

    def __del__(self):
        super().__del__()


class Manager(Employee):
    def __init__(self, name="", age=0, employee_id=None, salary=0.0, department="General"):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"|  Department           : {self.department:<27}|")


class Developer(Employee):
    def __init__(self, name="", age=0, employee_id=None, salary=0.0, programming_language="Python"):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"|  Programming Language : {self.programming_language:<27}|")


def get_valid_int(prompt):
    while True:
        val = input(prompt)
        if val.isdigit():
            return int(val)
        print("[!] Please enter a valid positive whole number.")


def get_valid_float(prompt):
    while True:
        val = input(prompt)
        if val.replace(".", "", 1).isdigit():
            return float(val)
        print("[!] Please enter a valid positive number.")


def print_banner():
    print("\n+======================================================+")
    print("|       PYTHON OOP PROJECT: EMPLOYEE MANAGEMENT        |")
    print("+======================================================+")


def print_menu():
    print("\n+------------------------------------------------------+")
    print("|                      MAIN MENU                       |")
    print("+------------------------------------------------------+")
    print("|  [1] Create a Person                                 |")
    print("|  [2] Create an Employee                              |")
    print("|  [3] Create a Manager                                |")
    print("|  [4] Create a Developer                              |")
    print("|  [5] Show Details                                    |")
    print("|  [6] Update Employee Details                         |")
    print("|  [7] Remove Employee                                 |")
    print("|  [8] Check Subclass Relationships (issubclass)       |")
    print("|  [9] Exit                                            |")
    print("+------------------------------------------------------+")


def print_records(title, records):
    if len(records) == 0:
        print(f"\n[!] No {title} records found.")
        return
    print(f"\n+------------------------------------------------------+")
    print(f"|  {title.upper():<52}|")
    print(f"+------------------------------------------------------+")
    for item in records:
        item.display()
        print("+------------------------------------------------------+")


def main():
    persons = []
    employees = []
    managers = []
    developers = []

    print_banner()

    while True:
        print_menu()
        choice = input("\n>> Enter your choice: ")

        match choice:
            case "1":
                print("\n--- Create Person ---")
                name = input("Enter Name: ")
                age = get_valid_int("Enter Age: ")
                p = Person(name, age)
                persons.append(p)
                print(f"\n[+] Person created: {name} (Age: {age})")

            case "2":
                print("\n--- Create Employee ---")
                name = input("Enter Name: ")
                age = get_valid_int("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = get_valid_float("Enter Salary: ")
                emp = Employee(name, age, emp_id, salary)
                employees.append(emp)
                print(
                    f"\n[+] Employee created: {name} | Age: {age} | "
                    f"ID: {emp.get_employee_id()} | Salary: ${emp.get_salary():.2f}"
                )

            case "3":
                print("\n--- Create Manager ---")
                name = input("Enter Name: ")
                age = get_valid_int("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = get_valid_float("Enter Salary: ")
                dept = input("Enter Department: ")
                mgr = Manager(name, age, emp_id, salary, dept)
                managers.append(mgr)
                print(
                    f"\n[+] Manager created: {name} | Age: {age} | "
                    f"ID: {mgr.get_employee_id()} | Salary: ${mgr.get_salary():.2f} | "
                    f"Department: {mgr.department}"
                )

            case "4":
                print("\n--- Create Developer ---")
                name = input("Enter Name: ")
                age = get_valid_int("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = get_valid_float("Enter Salary: ")
                lang = input("Enter Programming Language: ")
                dev = Developer(name, age, emp_id, salary, lang)
                developers.append(dev)
                print(
                    f"\n[+] Developer created: {name} | Age: {age} | "
                    f"ID: {dev.get_employee_id()} | Salary: ${dev.get_salary():.2f} | "
                    f"Language: {dev.programming_language}"
                )

            case "5":
                print("\n+------------------------------------------------------+")
                print("|                 CHOOSE DETAILS TO SHOW               |")
                print("+------------------------------------------------------+")
                print("|  [1] Person                                          |")
                print("|  [2] Employee                                        |")
                print("|  [3] Manager                                         |")
                print("|  [4] Developer                                       |")
                print("+------------------------------------------------------+")
                sub_choice = input("\n>> Enter your choice: ")

                match sub_choice:
                    case "1":
                        print_records("Person Details", persons)
                    case "2":
                        print_records("Employee Details", employees)
                    case "3":
                        print_records("Manager Details", managers)
                    case "4":
                        print_records("Developer Details", developers)
                    case _:
                        print("\n[!] Invalid choice!")

            case "6":
                print("\n--- Update Employee Details ---")
                target_id = input("Enter Employee ID to update: ")
                all_staff = employees + managers + developers
                found = False

                for staff in all_staff:
                    if staff.get_employee_id() == target_id:
                        found = True
                        print("\n+------------------------------------------------------+")
                        print("|                   UPDATE OPTIONS                     |")
                        print("+------------------------------------------------------+")
                        print("|  [1] Update Salary                                   |")
                        print("|  [2] Update Employee ID                              |")
                        print("+------------------------------------------------------+")
                        upd_choice = input("\n>> Enter your choice: ")

                        match upd_choice:
                            case "1":
                                new_salary = get_valid_float("Enter new Salary: ")
                                staff.set_salary(new_salary)
                                print(f"\n[+] Salary updated to ${staff.get_salary():.2f}.")
                            case "2":
                                new_id = input("Enter new Employee ID: ")
                                staff.set_employee_id(new_id)
                                print(f"\n[+] Employee ID updated to {staff.get_employee_id()}.")
                            case _:
                                print("\n[!] Invalid update choice.")
                        break

                if not found:
                    print(f"\n[!] No employee found with ID: {target_id}")

            case "7":
                print("\n--- Remove Employee ---")
                target_id = input("Enter Employee ID to remove: ")
                removed = False

                for i in range(len(employees)):
                    if employees[i].get_employee_id() == target_id:
                        obj = employees.pop(i)
                        del obj
                        removed = True
                        print(f"\n[-] Employee with ID {target_id} removed successfully.")
                        break

                if not removed:
                    for i in range(len(managers)):
                        if managers[i].get_employee_id() == target_id:
                            obj = managers.pop(i)
                            del obj
                            removed = True
                            print(f"\n[-] Manager with ID {target_id} removed successfully.")
                            break

                if not removed:
                    for i in range(len(developers)):
                        if developers[i].get_employee_id() == target_id:
                            obj = developers.pop(i)
                            del obj
                            removed = True
                            print(f"\n[-] Developer with ID {target_id} removed successfully.")
                            break

                if not removed:
                    print(f"\n[!] No employee found with ID: {target_id}")

            case "8":
                print("\n+------------------------------------------------------+")
                print("|           SUBCLASS VERIFICATION (issubclass)         |")
                print("+------------------------------------------------------+")
                print(f"|  Employee  -> Person    : {str(issubclass(Employee, Person)):<27}|")
                print(f"|  Manager   -> Employee  : {str(issubclass(Manager, Employee)):<27}|")
                print(f"|  Developer -> Employee  : {str(issubclass(Developer, Employee)):<27}|")
                print(f"|  Manager   -> Developer : {str(issubclass(Manager, Developer)):<27}|")
                print("+------------------------------------------------------+")

            case "9":
                persons.clear()
                employees.clear()
                managers.clear()
                developers.clear()
                print("\n+======================================================+")
                print("|  Exiting the system. All resources have been freed.  |")
                print("|                       Goodbye!                       |")
                print("+======================================================+")
                break

            case _:
                print("\n[!] Invalid choice! Please select a number from 1 to 9.")


main()