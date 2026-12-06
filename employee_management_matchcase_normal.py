class Person:
    def __init__(self, name="", age=0):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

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
            print("Invalid Employee ID! ID cannot be empty.")

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if salary >= 0:
            self.__salary = float(salary)
        else:
            print("Invalid Salary! Salary cannot be negative.")

    def display(self):
        super().display()
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: ${self.__salary}")

    def __del__(self):
        super().__del__()


class Manager(Employee):
    def __init__(self, name="", age=0, employee_id=None, salary=0.0, department="General"):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    def display(self):
        super().display()
        print(f"Department: {self.department}")


class Developer(Employee):
    def __init__(self, name="", age=0, employee_id=None, salary=0.0, programming_language="Python"):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print(f"Programming Language: {self.programming_language}")


def get_valid_int(prompt):
    while True:
        val = input(prompt)
        if val.isdigit():
            return int(val)
        print("Please enter a valid positive whole number.")


def get_valid_float(prompt):
    while True:
        val = input(prompt)
        if val.replace(".", "", 1).isdigit():
            return float(val)
        print("Please enter a valid positive number.")


def main():
    persons = []
    employees = []
    managers = []
    developers = []

    print("--- Python OOP Project: Employee Management System ---")

    while True:
        print("\nChoose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Create a Developer")
        print("5. Show Details")
        print("6. Update Employee Details")
        print("7. Remove Employee")
        print("8. Check Subclass Relationships (issubclass)")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        match choice:
            case "1":
                name = input("\nEnter Name: ")
                age = get_valid_int("Enter Age: ")
                p = Person(name, age)
                persons.append(p)
                print(f"\nPerson created with name: {name} and age: {age}.")

            case "2":
                name = input("\nEnter Name: ")
                age = get_valid_int("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = get_valid_float("Enter Salary: ")
                emp = Employee(name, age, emp_id, salary)
                employees.append(emp)
                print(
                    f"\nEmployee created with name: {name}, age: {age}, "
                    f"ID: {emp.get_employee_id()}, and salary: ${emp.get_salary()}."
                )

            case "3":
                name = input("\nEnter Name: ")
                age = get_valid_int("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = get_valid_float("Enter Salary: ")
                dept = input("Enter Department: ")
                mgr = Manager(name, age, emp_id, salary, dept)
                managers.append(mgr)
                print(
                    f"\nManager created with name: {name}, age: {age}, "
                    f"ID: {mgr.get_employee_id()}, salary: ${mgr.get_salary()}, "
                    f"and department: {mgr.department}."
                )

            case "4":
                name = input("\nEnter Name: ")
                age = get_valid_int("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = get_valid_float("Enter Salary: ")
                lang = input("Enter Programming Language: ")
                dev = Developer(name, age, emp_id, salary, lang)
                developers.append(dev)
                print(
                    f"\nDeveloper created with name: {name}, age: {age}, "
                    f"ID: {dev.get_employee_id()}, salary: ${dev.get_salary()}, "
                    f"and programming language: {dev.programming_language}."
                )

            case "5":
                print("\nChoose details to show:")
                print("1. Person")
                print("2. Employee")
                print("3. Manager")
                print("4. Developer")
                sub_choice = input("Enter your choice: ")

                match sub_choice:
                    case "1":
                        if len(persons) == 0:
                            print("\nNo Person records found.")
                        else:
                            print("\nPerson Details:")
                            for p in persons:
                                p.display()
                                print("-" * 25)

                    case "2":
                        if len(employees) == 0:
                            print("\nNo Employee records found.")
                        else:
                            print("\nEmployee Details:")
                            for e in employees:
                                e.display()
                                print("-" * 25)

                    case "3":
                        if len(managers) == 0:
                            print("\nNo Manager records found.")
                        else:
                            print("\nManager Details:")
                            for m in managers:
                                m.display()
                                print("-" * 25)

                    case "4":
                        if len(developers) == 0:
                            print("\nNo Developer records found.")
                        else:
                            print("\nDeveloper Details:")
                            for d in developers:
                                d.display()
                                print("-" * 25)

                    case _:
                        print("\nInvalid choice!")

            case "6":
                target_id = input("\nEnter Employee ID to update: ")
                all_staff = employees + managers + developers
                found = False

                for staff in all_staff:
                    if staff.get_employee_id() == target_id:
                        found = True
                        print("\nWhat would you like to update?")
                        print("1. Update Salary")
                        print("2. Update Employee ID")
                        upd_choice = input("Enter your choice: ")

                        match upd_choice:
                            case "1":
                                new_salary = get_valid_float("Enter new Salary: ")
                                staff.set_salary(new_salary)
                                print(f"Salary updated to ${staff.get_salary()}.")
                            case "2":
                                new_id = input("Enter new Employee ID: ")
                                staff.set_employee_id(new_id)
                                print(f"Employee ID updated to {staff.get_employee_id()}.")
                            case _:
                                print("Invalid update choice.")
                        break

                if not found:
                    print(f"No employee found with ID: {target_id}")

            case "7":
                target_id = input("\nEnter Employee ID to remove: ")
                removed = False

                for i in range(len(employees)):
                    if employees[i].get_employee_id() == target_id:
                        obj = employees.pop(i)
                        del obj
                        removed = True
                        print(f"Employee with ID {target_id} removed successfully.")
                        break

                if not removed:
                    for i in range(len(managers)):
                        if managers[i].get_employee_id() == target_id:
                            obj = managers.pop(i)
                            del obj
                            removed = True
                            print(f"Manager with ID {target_id} removed successfully.")
                            break

                if not removed:
                    for i in range(len(developers)):
                        if developers[i].get_employee_id() == target_id:
                            obj = developers.pop(i)
                            del obj
                            removed = True
                            print(f"Developer with ID {target_id} removed successfully.")
                            break

                if not removed:
                    print(f"No employee found with ID: {target_id}")

            case "8":
                print("\n--- Subclass Verification using issubclass() ---")
                print(f"Is Employee a subclass of Person? {issubclass(Employee, Person)}")
                print(f"Is Manager a subclass of Employee? {issubclass(Manager, Employee)}")
                print(f"Is Developer a subclass of Employee? {issubclass(Developer, Employee)}")
                print(f"Is Manager a subclass of Developer? {issubclass(Manager, Developer)}")

            case "9":
                persons.clear()
                employees.clear()
                managers.clear()
                developers.clear()
                print("\nExiting the system. All resources have been freed.")
                print("\nGoodbye!")
                break

            case _:
                print("\nInvalid choice! Please select a number from 1 to 9.")

        print("\n--- Choose another operation ---")


main()