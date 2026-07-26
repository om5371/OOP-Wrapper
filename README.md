# 📊 Employee Management System
---
## 🎯 Objective: 

To develop an interactive Employee Management System in Python that demonstrates core Object-Oriented Programming principles, including encapsulation, inheritance, and polymorphism, while offering a simple and efficient command-line interface for managing employee records.

---

## ✨ Overview

This project is designed as a beginner-friendly yet practical demonstration of Python OOP.  
It shows how inheritance, encapsulation, polymorphism, and `super()` work together in a structured application.

The program lets users create and inspect `Person`, `Employee`, `Manager`, and `Developer` objects through a simple command-line interface.

---

## 🚀 Highlights

- **Encapsulation:** Private attributes protect sensitive data such as `employee_id` and `salary`.
- **Inheritance:** `Employee` extends `Person`, while `Manager` and `Developer` extend `Employee`.
- **Polymorphism:** Each class can customize its own `display()` output.
- **`super()` usage:** Child classes reuse parent class initialization and behavior.
- **Interactive CLI:** A menu-based interface makes the program easy to test and explore.
- **Modern Python syntax:** Uses `match-case` for clean menu handling.

---

## 🧠 OOP Structure

```mermaid
graph TD;
    Person --> Employee;
    Employee --> Manager;
    Employee --> Developer;
```

---

## 📁 Project Layout

```text
├── main.py       # Interactive menu-driven application
├── models.py     # OOP classes: Person, Employee, Manager, Developer
├── README.md     # Project documentation
```
---
## 🖥️ Menu Preview

```text
--- Python OOP Project: Employee Management System ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit
```

---

## 📌 Class Details

### Person
Stores the basic information of an individual:
- Name
- Age

### Employee
Adds employee-specific data:
- Employee ID
- Salary

### Manager
Extends `Employee` and adds:
- Department

### Developer
Extends `Employee` and adds:
- Programming language

---

## 🧪 Example Output

```text
Enter your choice: 3

Enter Name: Alice Johnson
Enter Age: 40
Enter Employee ID: M456
Enter Salary: 80000
Enter Department: Sales

Manager created with name: Alice Johnson, age: 40, ID: M456, salary: $80000.0, and department: Sales.
```

---

## 🎬 Project Demonstration
  <a href="https://drive.google.com/file/d/1ZRVRKTW0AywMo3aAgl0GVsWIx9HgqPHK/view?usp=sharing">
    <img src="https://img.shields.io/badge/🎬%20Project%20Video-success?style=for-the-badge">
  </a>
</p>

---

## 🔍 What This Project Demonstrates

- Object-oriented class design.
- Access control using private attributes.
- Code reuse through inheritance.
- Runtime behavior customization using method overriding.
- Basic interactive program flow with user input.

---

## 📈 Future Improvements

- Add update, delete, and search features.
- Store records in JSON, CSV, or a database.
- Add input validation for age, salary, and IDs.
- Add support for multiple records display.
- Separate UI, logic, and data storage into different modules.

---

## 📝 Notes

- Python does not support traditional method overloading like Java or C++.
- `__del__` is not guaranteed to run immediately because Python uses garbage collection.
- If you want the README to stay accurate, only document features that exist in the code.

---

## 🤝 Contributing

Contributions are welcome. You can improve this project by:
- adding new roles,
- improving validation,
- enhancing the CLI,
- or refactoring the structure.

---

This project is open-source and available under the MIT License.
