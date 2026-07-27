class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Employee(Person):
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)
        # Encapsulation: Private attributes using double underscores
        self.__employee_id = employee_id
        self.__salary = salary

    # Getter methods to access private data
    def get_employee_id(self):
        return self.__employee_id

    def get_salary(self):
        return self.__salary

    # Method Overriding
    def display(self):
        super().display()
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: ${float(self.__salary):.1f}")


class Manager(Employee):
    def __init__(self, name, age, employee_id, salary, department):
        super().__init__(name, age, employee_id, salary)
        self.department = department

    # Method Overriding
    def display(self):
        super().display()
        print(f"Department: {self.department}")


class Developer(Employee):
    def __init__(self, name, age, employee_id, salary, programming_language):
        super().__init__(name, age, employee_id, salary)
        self.programming_language = programming_language

    # Method Overriding
    def display(self):
        super().display()
        print(f"Programming Language: {self.programming_language}")


def main():
    # Simple lists to store objects
    people = []
    employees = []
    managers = []

    print("--- Python OOP Project: Employee Management System ---")

    while True:
        print("\nChoose an operation:")
        print("1. Create a Person")
        print("2. Create an Employee")
        print("3. Create a Manager")
        print("4. Show Details")
        print("5. Exit")

        choice = int(input("\nEnter your choice: "))

        # Pattern matching for main menu choices
        match choice:
            case 1:
                name = input("\nEnter Name: ")
                age = input("Enter Age: ")
                
                person = Person(name, age)
                people.append(person)
                
                print(f"\nPerson created with name: {person.name} and age: {person.age}.")
                print("\n--- Choose another operation ---")

            case 2:
                name = input("\nEnter Name: ")
                age = input("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = input("Enter Salary: ")
                
                emp = Employee(name, age, emp_id, salary)
                employees.append(emp)
                
                print(f"\nEmployee created with name: {emp.name}, age: {emp.age}, ID: {emp.get_employee_id()}, and salary: ${float(emp.get_salary()):.1f}.")
                print("\n--- Choose another operation ---")

            case 3:
                name = input("\nEnter Name: ")
                age = input("Enter Age: ")
                emp_id = input("Enter Employee ID: ")
                salary = input("Enter Salary: ")
                dept = input("Enter Department: ")
                
                mgr = Manager(name, age, emp_id, salary, dept)
                managers.append(mgr)
                
                print(f"\nManager created with name: {mgr.name}, age: {mgr.age}, ID: {mgr.get_employee_id()}, salary: ${float(mgr.get_salary()):.1f}, and department: {mgr.department}.")
                print("\n--- Choose another operation ---")

            case 4:
                print("\nChoose details to show:")
                print("1. Person")
                print("2. Employee")
                print("3. Manager")
                sub_choice = int(input("Enter your choice: "))

                match sub_choice:
                    case 1:
                        if people:
                            print("\nPerson Details:")
                            people[-1].display()
                        else:
                            print("\nNo Person record found.")
                    case 2:
                        if employees:
                            print("\nEmployee Details:")
                            employees[-1].display()
                        else:
                            print("\nNo Employee record found.")
                    case 3:
                        if managers:
                            print("\nManager Details:")
                            managers[-1].display()
                        else:
                            print("\nNo Manager record found.")
                    case _:
                        print("\nInvalid selection.")

                print("\n--- Choose another operation ---")

            case 5:
                print("\nExiting the system. All resources have been freed.")
                print("\nGoodbye!")
                break

            case _:
                print("\nInvalid choice! Please select an option between 1 and 5.")


if __name__ == "__main__":
    main()