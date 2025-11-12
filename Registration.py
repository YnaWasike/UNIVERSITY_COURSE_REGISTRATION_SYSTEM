"""
Title: University Course Registration System – Metrics-Based Refactoring
Group Members:
- WASIKE YNNAH-INTE/MG/3277/09/22
- FAITH CHELANGAT-INTE/MG/1950/09/22
- ALEX MUKELI-INTE/MG/1946/09/22
- Frankline Kipkoech-INTE/MG/2557/09/22

GitHub Repository:
- https://github.com/YnaWasike/UNIVERSITY_COURSE_REGISTRATION_SYSTEM.git

This refactored version improves maintainability by:
- Reducing Cyclomatic Complexity
- Increasing Cohesion (LCOM)
- Reducing Coupling (CBO)
- Simplifying control flow and responsibilities
"""

from datetime import datetime


class Person:
    def __init__(self, person_id, name, email, phone=None):
        self.person_id = person_id
        self.name = name
        self.email = email
        self.phone = phone
        self.role = None

    def display_info(self):
        print(f"ID: {self.person_id}, Name: {self.name}, Email: {self.email}, Phone: {self.phone}")

    def update_contact(self, email, phone):
        self.email = email
        self.phone = phone
        print(f"{self.name}'s contact updated successfully.\n")


class Student(Person):
    GRADE_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "E": 0}

    def __init__(self, student_id, name, email, phone=None):
        super().__init__(student_id, name, email, phone)
        self.role = "Student"
        self.courses = []
        self.grades = {}
        self.attendance = {}
        self.last_login = datetime.now()

   
    def register_course(self, course):
        if course.code not in [c.code for c in self.courses]:
            self.courses.append(course)
            print(f"{self.name} registered for {course.title}")
        else:
            print(f"{self.name} is already registered for {course.title}")


    def calculate_gpa(self):
        if not self.grades:
            return 0
        total_points = sum(self.GRADE_POINTS.get(grade, 0) for grade in self.grades.values())
        return round(total_points / len(self.grades), 2)

    def calculate_attendance_rate(self):
        if not self.attendance:
            return 0
        total_rate = sum(
            (sum(records) / len(records)) * 100 for records in self.attendance.values() if records
        )
        return round(total_rate / len(self.attendance), 1)

    def evaluate_performance(self):
        gpa = self.calculate_gpa()
        attendance = self.calculate_attendance_rate()
        print(f"GPA: {gpa}, Attendance: {attendance}%")

        if gpa >= 3.5 and attendance >= 90:
            print("Excellent performance!")
        elif gpa < 2.0 or attendance < 60:
            print("Warning: Poor performance")
        print() 
        return gpa


class Course:
    def __init__(self, code, title, credit_hours, lecturer=None):
        self.code = code
        self.title = title
        self.credit_hours = credit_hours
        self.lecturer = lecturer
        self.students = []

    def enroll_student(self, student):
        if student not in self.students:
            self.students.append(student)
            student.register_course(self)
            print(f"{student.name} added to {self.title}\n")

    def display_details(self):
        lecturer_name = self.lecturer.name if self.lecturer else "TBA"
        print(f"{self.code}: {self.title}, Credits: {self.credit_hours}, Lecturer: {lecturer_name}")
        if self.students:
            print("  Enrolled Students:")
            for s in self.students:
                print(f"   - {s.name}")
        else:
            print("  No students enrolled yet.")
        print()



class Lecturer(Person):
    def __init__(self, staff_id, name, email, department):
        super().__init__(staff_id, name, email)
        self.role = "Lecturer"
        self.department = department
        self.courses = []

    def assign_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
            course.lecturer = self
            print(f"{self.name} assigned to {course.title}\n")

    def submit_grade(self, student, course_code, grade):
        student.grades[course_code] = grade
        print(f"Assigned grade {grade} to {student.name} for {course_code}")

    def print_summary(self):
        print(f"Lecturer: {self.name} ({self.department})")
        for c in self.courses:
            print(f"  Teaching: {c.title} ({len(c.students)} students)")
        print()



class Registrar:
    def __init__(self):
        self.students = []
        self.courses = []
        self.lecturers = []


    def add_student(self, student): self.students.append(student)
    def add_course(self, course): self.courses.append(course)
    def add_lecturer(self, lecturer): self.lecturers.append(lecturer)

   
    def print_courses(self):
        print(" Course List ")
        for course in self.courses:
            course.display_details()

    def print_lecturers(self):
        print(" Lecturers ")
        for lecturer in self.lecturers:
            lecturer.print_summary()

    def print_student_reports(self):
        print("Student Reports")
        for student in self.students:
            student.evaluate_performance()

    def full_report(self):
        print("UNIVERSITY REPORT")
        self.print_courses()
        self.print_lecturers()
        self.print_student_reports()
        print(" END OF REPORT \n")


def setup_sample_data():
    """Creates and returns sample data for demonstration."""
    registrar = Registrar()

    # Create courses
    c1 = Course("CS101", "Intro to Programming", 3)
    c2 = Course("CS201", "Data Structures", 4)
    registrar.add_course(c1)
    registrar.add_course(c2)

    # Create lecturer
    l1 = Lecturer("L001", "Dr. Smith", "smith@uni.com", "Computer Science")
    registrar.add_lecturer(l1)
    l1.assign_course(c1)

    # Create students
    s1 = Student("S001", "Alice", "alice@uni.com")
    s2 = Student("S002", "Bob", "bob@uni.com")
    registrar.add_student(s1)
    registrar.add_student(s2)

    # Enroll students and record grades
    c1.enroll_student(s1)
    c1.enroll_student(s2)
    l1.submit_grade(s1, "CS101", "A")
    l1.submit_grade(s2, "CS101", "B")

    # Attendance
    s1.attendance["CS101"] = [True, True, False, True]
    s2.attendance["CS101"] = [True, False, True, False]

    return registrar


def main():
    registrar = setup_sample_data()
    registrar.full_report()


if __name__ == "__main__":
    main()
