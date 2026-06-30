from models.student import Student
from services.student_manager import StudentManager


def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Exit")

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

                print("\n✅ Student added successfully!")

            except ValueError:
                print("\n❌ Invalid input. Please enter the correct data types.")

        elif choice == "2":
            students = manager.get_all_students()

            if not students:
                print("\nNo students found.")
            else:
                print("\n===== Student List =====")
                for student in students:
                    print(student)


        elif choice == "3":
            print("\nThank you for using Student Management System.")
            break

        else:
            print("\n❌ Invalid choice.")


if __name__ == "__main__":
    main()