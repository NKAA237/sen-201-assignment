NAME: CHUKWUMA MICHAEL NKACHUKWU
MATRIC: 24/15970
DEPARTMENT: CYBERSECURITY
# ================================
# Student Enrollment System
# ================================

# Entity Classes
class Student:
    def __init__(self, student_id, full_name, email):
        self.student_id = student_id
        self.full_name = full_name
        self.email = email

class Course:
    def __init__(self, course_id, course_name, credit_hours):
        self.course_id = course_id
        self.course_name = course_name
        self.credit_hours = credit_hours

class Enrollment:
    def __init__(self, enrollment_id, student_id, course_id, semester):
        self.enrollment_id = enrollment_id
        self.student_id = student_id
        self.course_id = course_id
        self.semester = semester

# Data Storage
students = {}
courses = {}
enrollments = []

# Business Logic Functions
def add_student(student_id, full_name, email):
    if student_id in students:
        print("Student already exists!")
    else:
        students[student_id] = Student(student_id, full_name, email)
        print(f"Student {full_name} added successfully.")

def add_course(course_id, course_name, credit_hours):
    if course_id in courses:
        print("Course already exists!")
    else:
        courses[course_id] = Course(course_id, course_name, credit_hours)
        print(f"Course {course_name} added successfully.")

def enroll_student(enrollment_id, student_id, course_id, semester):
    if student_id not in students:
        print("Student not found!")
        return
    if course_id not in courses:
        print("Course not found!")
        return
    enrollments.append(Enrollment(enrollment_id, student_id, course_id, semester))
    print(f"Student {student_id} enrolled in course {course_id} for {semester}.")

def view_enrollments():
    for e in enrollments:
        student = students[e.student_id].full_name
        course = courses[e.course_id].course_name
        print(f"Enrollment {e.enrollment_id}: {student} -> {course} ({e.semester})")

# ================================
# Demo Run
# ================================
add_student("S001", "Alice Johnson", "alice@example.com")
add_student("S002", "Bob Smith", "bob@example.com")

add_course("C101", "Software Engineering", 3)
add_course("C102", "Database Systems", 4)

enroll_student("E001", "S001", "C101", "Fall 2025")
enroll_student("E002", "S002", "C102", "Fall 2025")

view_enrollments()

