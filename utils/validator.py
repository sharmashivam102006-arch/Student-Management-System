import re


def validate_student_id(student_id):
    return isinstance(student_id, int) and student_id > 0


def validate_name(name):
    return len(name.strip()) >= 3


def validate_age(age):
    return 16 <= age <= 35


def validate_semester(semester):
    return 1 <= semester <= 8


def validate_cgpa(cgpa):
    return 0 <= cgpa <= 10


def validate_phone(phone):
    return phone.isdigit() and len(phone) == 10


def validate_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, email) is not None