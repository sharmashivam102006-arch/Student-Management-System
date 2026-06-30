import json
import csv
from models import student
from models.student import Student


class StudentManager:
    def __init__(self):
        self.file_path = "data/students.json"
        self.students = []
        self.load_students()

    def load_students(self):
        """Load students from JSON file."""
        try:
            with open(self.file_path, "r") as file:
                data = json.load(file)
                self.students = [Student.from_dict(student) for student in data]
        except (FileNotFoundError, json.JSONDecodeError):
            self.students = []

    def save_students(self):
        """Save students to JSON file."""
        with open(self.file_path, "w") as file:
            json.dump(
                [student.to_dict() for student in self.students],
                file,
                indent=4
            )

    def add_student(self, student):
        """Add a new student and save to JSON."""
        self.students.append(student)
        self.save_students()

    def get_all_students(self):
        """Return all students."""
        return self.students
    
    def search_student(self, student_id):
        """
        Search a student by Student ID.
        Returns the Student object if found, otherwise None.
        """
        for student in self.students:
            if student.student_id == student_id:
                return student

        return None

    def update_student(self, student_id, updated_student):
        """
        Update an existing student's details.
        """
        for index, student in enumerate(self.students):
            if student.student_id == student_id:
                self.students[index] = updated_student
                self.save_students()
                return True

        return False
    
    def delete_student(self, student_id):
        """
        Delete a student by Student ID.
        Returns True if deleted, otherwise False.
        """
        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                self.save_students()
                return True

        return False
    
    def sort_students(self, key):
        """
        Sort students based on the given key.
        """
        if key == "name":
            return sorted(self.students, key=lambda student: student.name.lower())

        elif key == "cgpa":
            return sorted(self.students, key=lambda student: student.cgpa, reverse=True)

        elif key == "semester":
            return sorted(self.students, key=lambda student: student.semester)

        return self.students
    
    def export_to_csv(self):
        """
        Export all students to a CSV file.
        """
        file_path = "exports/students.csv"

        with open(file_path, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            # Header
            writer.writerow([
                "Student ID",
                "Name",
                "Age",
                "Course",
                "Semester",
                "CGPA",
                "Email",
                "Phone"
            ])

            # Student Data
            for student in self.students:
                writer.writerow([
                    student.student_id,
                    student.name,
                    student.age,
                    student.course,
                    student.semester,
                    student.cgpa,
                    student.email,
                    student.phone
                ])

        return file_path
    
    def student_exists(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return True
        return False
    
    def get_dashboard(self):
        """
        Return dashboard statistics.
        """

        if not self.students:
           return None

        total_students = len(self.students)

        highest_cgpa = max(self.students, key=lambda student: student.cgpa)

        lowest_cgpa = min(self.students, key=lambda student: student.cgpa)

        average_cgpa = sum(student.cgpa for student in self.students) / total_students

        average_age = sum(student.age for student in self.students) / total_students

        courses = {}

        for student in self.students:
            if student.course in courses:
                courses[student.course] += 1
            else:
                courses[student.course] = 1

        return {
            "total_students": total_students,
            "highest_cgpa": highest_cgpa,
            "lowest_cgpa": lowest_cgpa,
            "average_cgpa": average_cgpa,
            "average_age": average_age,
            "courses": courses
        }