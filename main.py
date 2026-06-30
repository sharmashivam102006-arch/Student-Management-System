from utils.validator import *
from models.student import Student
from services.student_manager import StudentManager
from ui.display import *


def main():
    manager = StudentManager()

    while True:
        show_title()
        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                student_id = int(input("Student ID: "))
                name = input("Name: ")
                age = int(input("Age: "))
                course = input("Course: ")
                semester = int(input("Semester: "))
                cgpa = float(input("CGPA: "))
                email = input("Email: ")
                phone = input("Phone: ")

                if not validate_student_id(student_id):
                    error("❌ Invalid Student ID")
                    continue

                if not validate_name(name):
                    error("❌ Name must contain at least 3 characters.")
                    continue

                if not validate_age(age):
                    error("❌ Age must be between 16 and 35.")
                    continue

                if not validate_semester(semester):
                    error("❌ Semester must be between 1 and 8.")
                    continue

                if not validate_cgpa(cgpa):
                    error("❌ CGPA must be between 0 and 10.")
                    continue

                if not validate_email(email):
                    error("❌ Invalid Email Address.")
                    continue

                if not validate_phone(phone):
                    error("❌ Phone Number must contain exactly 10 digits.")
                    continue
                
                if manager.student_exists(student_id):
                    error("❌ Student ID already exists.")
                    continue

                student = Student(
                    student_id,
                    name,
                    age,
                    course,
                    semester,
                    cgpa,
                    email,
                    phone
                )

                manager.add_student(student)

                success("Student added successfully!")

            except ValueError:
                error("\n❌ Invalid input. Please enter the correct data types.")

        elif choice == "2":
            students = manager.get_all_students()
            display_students(students)

        elif choice == "3":
            try:
                student_id = int(input("\nEnter Student ID to search: "))

                student = manager.search_student(student_id)

                if student:
                    print("\n========== STUDENT FOUND ==========")
                    print(f"Student ID : {student.student_id}")
                    print(f"Name       : {student.name}")
                    print(f"Age        : {student.age}")
                    print(f"Course     : {student.course}")
                    print(f"Semester   : {student.semester}")
                    print(f"CGPA       : {student.cgpa}")
                    print(f"Email      : {student.email}")
                    print(f"Phone      : {student.phone}")
                else:
                    error("\n❌ Student not found.")

            except ValueError:
                error("\n❌ Please enter a valid Student ID.")

        elif choice == "4":
            try:
                student_id = int(input("\nEnter Student ID to update: "))

                student = manager.search_student(student_id)

                if student:

                    print("\nEnter New Details")

                    name = input("Name: ")
                    age = int(input("Age: "))
                    course = input("Course: ")
                    semester = int(input("Semester: "))
                    cgpa = float(input("CGPA: "))
                    email = input("Email: ")
                    phone = input("Phone: ")

                    updated_student = Student(
                        student_id,
                        name,
                        age,
                        course,
                        semester,
                        cgpa,
                        email,
                        phone
                )

                    manager.update_student(student_id, updated_student)

                    success("Student updated successfully!")

                else:
                    error("\n❌ Student not found.")

            except ValueError:
                error("\n❌ Invalid input.")

        elif choice == "5":
            try:
                student_id = int(input("\nEnter Student ID to delete: "))

                deleted = manager.delete_student(student_id)

                if deleted:
                    success("Student deleted successfully!")
                else:
                    error("\n❌ Student not found.")

            except ValueError:
                error("\n❌ Please enter a valid Student ID.")

        elif choice == "6":

            print("\nSort By")
            print("1. Name")
            print("2. CGPA")
            print("3. Semester")

            option = input("Choose: ")

            if option == "1":
                students = manager.sort_students("name")

            elif option == "2":
                students = manager.sort_students("cgpa")

            elif option == "3":
                students = manager.sort_students("semester")

            else:
                print("Invalid Option")
                continue

            print("\n========== SORTED STUDENTS ==========\n")

            display_students(students)

        elif choice == "7":

            file_path = manager.export_to_csv()

            print("\n===================================")
            success("Students exported successfully!")
            print(f"📄 File saved at: {file_path}")
            print("===================================")

        elif choice == "8":

            dashboard = manager.get_dashboard()

            if dashboard is None:
                error("No students available.")
            else:
                print("\n========== DASHBOARD ==========")

                print(f"Total Students : {dashboard['total_students']}")

                print(
                    f"Highest CGPA   : {dashboard['highest_cgpa'].name} ({dashboard['highest_cgpa'].cgpa})"
                )

                print(
                    f"Lowest CGPA    : {dashboard['lowest_cgpa'].name} ({dashboard['lowest_cgpa'].cgpa})"
                )

                print(
                    f"Average CGPA   : {dashboard['average_cgpa']:.2f}"
                )

                print(
                    f"Average Age    : {dashboard['average_age']:.2f}"
                )

                print("\nStudents by Course")

                for course, count in dashboard["courses"].items():
                    print(f"{course} : {count}")

        elif choice == "9":
            print("\nThank you for using Student Management System.")
            break

        else:
            error("\n❌ Invalid choice.")


if __name__ == "__main__":
    main()