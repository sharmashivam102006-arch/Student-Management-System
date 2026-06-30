class Student:
    def __init__(self, student_id, name, age, course, semester, cgpa, email, phone):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course
        self.semester = semester
        self.cgpa = cgpa
        self.email = email
        self.phone = phone

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age,
            "course": self.course,
            "semester": self.semester,
            "cgpa": self.cgpa,
            "email": self.email,
            "phone": self.phone
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["student_id"],
            data["name"],
            data["age"],
            data["course"],
            data["semester"],
            data["cgpa"],
            data["email"],
            data["phone"]
        )

    def __str__(self):
        return (
            f"ID: {self.student_id} | "
            f"Name: {self.name} | "
            f"Age: {self.age} | "
            f"Course: {self.course} | "
            f"Semester: {self.semester} | "
            f"CGPA: {self.cgpa} | "
            f"Email: {self.email} | "
            f"Phone: {self.phone}"
        )