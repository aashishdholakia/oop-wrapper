class Employee:
    def __init__(self, employee_id, name, age, salary=0):
        self.__employee_id = employee_id    
        self.name = name
        self.age = age
        self.__salary = salary              

    def __del__(self):                     
        pass

    
    def get_employee_id(self):
        print("ID:", self.__employee_id)

    def get_salary(self):
        print("Salary:", self.__salary)

  
    def set_employee_id(self, employee_id):
        self.__employee_id = employee_id

    def set_salary(self, salary):
        if salary < 0:
            print("Salary cannot be negative")
        else:
            self.__salary = salary
            print("Salary saved")

    def display(self):
        self.get_employee_id()
        print("Name:", self.name)
        print("Age:", self.age)
        self.get_salary()


class Manager(Employee):
    def __init__(self, employee_id, name, age, salary=0, department="HR"):
        super().__init__(employee_id, name, age, salary)
        self.department = department

    def display(self):
        super().display()
        print("Department:", self.department)


class Developer(Employee):
    def __init__(self, employee_id, name, age, salary=0, programming_language="Python"):
        super().__init__(employee_id, name, age, salary)
        self.programming_language = programming_language

    def display(self):
        super().display()
        print("Programming Language:", self.programming_language)


employees = {}

while True:
    print("\n1. Add Employee")
    print("2. Add Manager")
    print("3. Add Developer")
    print("4. Show All")
    print("5. Update Salary")
    print("6. Remove Employee")
    print("7. Check Subclass")
    print("8. Exit")
    choice = input("Enter choice: ")

    if choice in ["1", "2", "3"]:
        emp_id = input("Enter ID: ")
        if emp_id in employees:
            print("ID already exists")
        else:
            name = input("Enter name: ")
            age = int(input("Enter age: "))
            salary = float(input("Enter salary: "))

            if choice == "1":
                employees[emp_id] = Employee(emp_id, name, age, salary)
            elif choice == "2":
                department = input("Enter department: ")
                employees[emp_id] = Manager(emp_id, name, age, salary, department)
            else:
                language = input("Enter programming language: ")
                employees[emp_id] = Developer(emp_id, name, age, salary, language)
            print("Added successfully")

    elif choice == "4":
        if not employees:
            print("No employees")
        for emp in employees.values():
            print()
            emp.display()

    elif choice == "5":
        emp_id = input("Enter ID: ")
        if emp_id in employees:
            salary = float(input("Enter new salary: "))
            employees[emp_id].set_salary(salary)
        else:
            print("Employee not found")

    elif choice == "6":
        emp_id = input("Enter ID: ")
        if emp_id in employees:
            del employees[emp_id]
            print("Removed successfully")
        else:
            print("Employee not found")

    elif choice == "7":
        print("Manager:", issubclass(Manager, Employee))
        print("Developer:", issubclass(Developer, Employee))

    elif choice == "8":
        print("Thank you")
        break

    else:
        print("Wrong choice")