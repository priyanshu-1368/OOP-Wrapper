# PR. 5: OOP Wrapper — Employee Management System

A menu-driven **Employee Management System** built in Python with an ASCII console interface to demonstrate core Object-Oriented Programming (OOP) principles and `match-case` control flow.

## OOP Concepts Implemented

| Concept | Implementation in Project |
| :--- | :--- |
| **Classes & Objects** | `Person`, `Employee`, `Manager`, and `Developer` classes using `self` to access instance attributes. |
| **Constructors & Destructors** | `__init__()` initializes object attributes and `__del__()` handles resource cleanup when objects are deleted or cleared. |
| **Encapsulation** | `Employee` stores `__employee_id` and `__salary` as private attributes with `get_employee_id()`, `set_employee_id()`, `get_salary()`, and `set_salary()` methods. |
| **Inheritance** | `Employee` inherits from `Person`; `Manager` and `Developer` inherit from `Employee` and add `department` and `programming_language` respectively. |
| **Method Overloading** | `Employee.__init__()` uses default parameter values (`name=""`, `age=0`, `employee_id=None`, `salary=0.0`) so objects can be created with different argument combinations. |
| **Method Overriding** | `Employee`, `Manager`, and `Developer` each override `display()` to print their role-specific fields inside the ASCII record card. |
| **`super()` & `issubclass()`** | `super()` invokes parent constructors and `display()` methods; `issubclass()` verifies class hierarchy relationships from the menu. |

## Menu Operations

1. **Create a Person** — Add a `Person` with name and age.
2. **Create an Employee** — Add an `Employee` with name, age, Employee ID, and salary.
3. **Create a Manager** — Add a `Manager` with an assigned department.
4. **Create a Developer** — Add a `Developer` with a primary programming language.
5. **Show Details** — Display stored records in formatted ASCII cards by role (`Person`, `Employee`, `Manager`, or `Developer`).
6. **Update Employee Details** — Update an employee's salary or Employee ID using setter methods.
7. **Remove Employee** — Remove an employee, manager, or developer by Employee ID and free the object using `del`.
8. **Check Subclass Relationships** — Verify inheritance relationships using `issubclass()`.
9. **Exit** — Clear all stored records and exit the program cleanly.

## Assumptions

- **Python Version**: Uses `match-case` statements for menu routing, which requires **Python 3.10 or higher**.
- **Method Overloading in Python**: Because Python does not support multiple methods with the same name in a class, constructor overloading is implemented using default arguments in `__init__()`.
- **In-Memory Storage**: All created objects are stored in Python lists (`persons`, `employees`, `managers`, `developers`) during the session without external file or database persistence.
- **Input Validation**: Age and salary inputs are validated using string checks (`isdigit()`) so invalid entries prompt the user again without crashing.
- **Unique Employee IDs**: Employee IDs are assumed to be unique when searching, updating, or removing records.

## How to Run

1. Ensure **Python 3.10+** is installed on your machine.
2. Run the program from your terminal:

```bash
python employee_management_matchcase.py
```

3. Use the numbered menu options (`1`–`9`) to interact with the system.

## Console Outputs (All 9 Operations)

### Startup Banner & Main Menu

![Startup Banner & Main Menu](Screenshots/image%20(1).png)

```text
+======================================================+
|       PYTHON OOP PROJECT: EMPLOYEE MANAGEMENT        |
+======================================================+

+------------------------------------------------------+
|                      MAIN MENU                       |
+------------------------------------------------------+
|  [1] Create a Person                                 |
|  [2] Create an Employee                              |
|  [3] Create a Manager                                |
|  [4] Create a Developer                              |
|  [5] Show Details                                    |
|  [6] Update Employee Details                         |
|  [7] Remove Employee                                 |
|  [8] Check Subclass Relationships (issubclass)       |
|  [9] Exit                                            |
+------------------------------------------------------+
```

### 1. Create a Person

![1. Create a Person](Screenshots/image%20(2).png)

```text
>> Enter your choice: 1

--- Create Person ---
Enter Name: Aarav Sharma
Enter Age: 30

[+] Person created: Aarav Sharma (Age: 30)
```

### 2. Create an Employee

![2. Create an Employee](Screenshots/image%20(3).png)

```text
>> Enter your choice: 2

--- Create Employee ---
Enter Name: Priya Patel
Enter Age: 28
Enter Employee ID: E123
Enter Salary: 50000

[+] Employee created: Priya Patel | Age: 28 | ID: E123 | Salary: ₹50000.00
```

### 3. Create a Manager

![3. Create a Manager](Screenshots/image%20(4).png)

```text
>> Enter your choice: 3

--- Create Manager ---
Enter Name: Vikram Mehta
Enter Age: 40
Enter Employee ID: M456
Enter Salary: 80000
Enter Department: Sales

[+] Manager created: Vikram Mehta | Age: 40 | ID: M456 | Salary: ₹80000.00 | Department: Sales
```

### 4. Create a Developer

![4. Create a Developer](Screenshots/image%20(5).png)

```text
>> Enter your choice: 4

--- Create Developer ---
Enter Name: Neha Verma
Enter Age: 26
Enter Employee ID: D789
Enter Salary: 65000
Enter Programming Language: Python

[+] Developer created: Neha Verma | Age: 26 | ID: D789 | Salary: ₹65000.00 | Language: Python
```

### 5. Show Details

![5. Show Details](Screenshots/image%20(6).png)

```text
>> Enter your choice: 5

+------------------------------------------------------+
|                 CHOOSE DETAILS TO SHOW               |
+------------------------------------------------------+
|  [1] Person                                          |
|  [2] Employee                                        |
|  [3] Manager                                         |
|  [4] Developer                                       |
+------------------------------------------------------+

>> Enter your choice: 3

+------------------------------------------------------+
|  MANAGER DETAILS                                     |
+------------------------------------------------------+
|  Name                 : Vikram Mehta               |
|  Age                  : 40                         |
|  Employee ID          : M456                       |
|  Salary               : ₹80000.00                  |
|  Department           : Sales                      |
+------------------------------------------------------+
```

### 6. Update Employee Details

![6. Update Employee Details](Screenshots/image%20(7).png)

```text
>> Enter your choice: 6

--- Update Employee Details ---
Enter Employee ID to update: E123

+------------------------------------------------------+
|                   UPDATE OPTIONS                     |
+------------------------------------------------------+
|  [1] Update Salary                                   |
|  [2] Update Employee ID                              |
+------------------------------------------------------+

>> Enter your choice: 1
Enter new Salary: 55000

[+] Salary updated to ₹55000.00.
```

### 7. Remove Employee

![7. Remove Employee](Screenshots/image%20(8).png)

```text
>> Enter your choice: 7

--- Remove Employee ---
Enter Employee ID to remove: D789

[-] Developer with ID D789 removed successfully.
```

### 8. Check Subclass Relationships (`issubclass`)

![8. Check Subclass Relationships](Screenshots/image%20(9).png)

```text
>> Enter your choice: 8

+------------------------------------------------------+
|           SUBCLASS VERIFICATION (issubclass)         |
+------------------------------------------------------+
|  Employee  -> Person    : True                       |
|  Manager   -> Employee  : True                       |
|  Developer -> Employee  : True                       |
|  Manager   -> Developer : False                      |
+------------------------------------------------------+
```

### 9. Exit

![9. Exit](Screenshots/image%20(10).png)

```text
>> Enter your choice: 9

+======================================================+
|  Exiting the system. All resources have been freed.  |
|                       Goodbye!                       |
+======================================================+
```