from models.student import Student
from services.student_manager import StudentManager


def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Sort Students")
        print("7. Export Students to CSV")
        print("8. Exit")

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
                    print("\n❌ Student not found.")

            except ValueError:
                print("\n❌ Please enter a valid Student ID.")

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

                    print("\n✅ Student updated successfully!")

                else:
                    print("\n❌ Student not found.")

            except ValueError:
                print("\n❌ Invalid input.")

        elif choice == "5":
            try:
                student_id = int(input("\nEnter Student ID to delete: "))

                deleted = manager.delete_student(student_id)

                if deleted:
                    print("\n✅ Student deleted successfully!")
                else:
                    print("\n❌ Student not found.")

            except ValueError:
                print("\n❌ Please enter a valid Student ID.")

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

            for student in students:
                print(f"ID        : {student.student_id}")
                print(f"Name      : {student.name}")
                print(f"Semester  : {student.semester}")
                print(f"CGPA      : {student.cgpa}")
                print("-" * 40)

        elif choice == "7":

            file_path = manager.export_to_csv()

            print("\n===================================")
            print("✅ Students exported successfully!")
            print(f"📄 File saved at: {file_path}")
            print("===================================")

        elif choice == "8":
            print("\nThank you for using Student Management System.")
            break

        else:
            print("\n❌ Invalid choice.")


if __name__ == "__main__":
    main()