# 🎓 Student Management System

A modular, command-line based **Student Management System** built with Python. This project demonstrates object-oriented programming, file handling, JSON data storage, input validation, logging, CSV export, and a modern terminal interface using the Rich library.

---

## 📌 Features

* ➕ Add Student
* 📋 View All Students
* 🔍 Search Student by ID
* ✏️ Update Student Details
* 🗑️ Delete Student
* 📊 Sort Students (Name, CGPA, Semester)
* 📄 Export Student Records to CSV
* 📈 Dashboard Analytics
* ✅ Input Validation
* 🚫 Duplicate Student ID Detection
* 🎨 Rich Terminal UI
* 📝 Application Logging
* 💾 Persistent JSON Storage

---

## 🛠️ Tech Stack

* Python 3
* Object-Oriented Programming (OOP)
* JSON
* CSV
* Rich
* Logging
* Git & GitHub

---

## 📂 Project Structure

```text
Student-Management-System/
│
├── assets/
│   └── screenshots/
│
├── data/
│   └── students.json
│
├── exports/
│   └── students.csv
│
├── logs/
│   └── app.log
│
├── models/
│   └── student.py
│
├── services/
│   └── student_manager.py
│
├── ui/
│   └── display.py
│
├── utils/
│   ├── logger.py
│   └── validator.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Features Overview

### Student Management

* Add new students
* View all students
* Search students by Student ID
* Update student information
* Delete student records

### Data Management

* Store student records in JSON
* Export records to CSV
* Automatic data persistence

### Validation

* Unique Student ID
* Email validation
* Phone number validation
* Age validation
* Semester validation
* CGPA validation

### Dashboard Analytics

* Total Students
* Highest CGPA
* Lowest CGPA
* Average CGPA
* Average Age
* Students by Course

### Logging

The application records important events such as:

* Student Added
* Student Updated
* Student Deleted
* Student Search
* CSV Export
* Application Exit

Logs are stored in:

```text
logs/app.log
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Student-Management-System.git
```

### Navigate to the project

```bash
cd Student-Management-System
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py
```

---

## 📸 Screenshots

### Main Menu

![Main Menu](image.png)

### Student Records

![Student Records](image-1.png)

### Search Student

![Search Student](image-2.png)

### Dashboard

![Dashboard](image-3.png)

### CSV Export

![CSV Export](image-4.png)

---

## 📈 Future Improvements

* Tkinter GUI Version
* SQLite Database Integration
* Authentication System
* Multiple User Roles
* Report Generation (PDF)
* Data Visualization Charts
* REST API Integration
* Unit Testing

---

## 🎯 Learning Outcomes

This project helped strengthen my understanding of:

* Object-Oriented Programming
* Python File Handling
* JSON Data Management
* CSV Operations
* Exception Handling
* Modular Project Structure
* Input Validation
* Logging
* Git & GitHub
* Building maintainable CLI applications

---

## 👨‍💻 Author

**Shivam Sharma**

* GitHub: https://github.com/sharmashivam102006-arch
* LinkedIn: https://www.linkedin.com/in/shivam102006

---

## ⭐ If you found this project useful, consider giving it a star!
