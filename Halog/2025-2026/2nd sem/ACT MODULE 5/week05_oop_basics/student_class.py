class Student_rbh:
    def __init__(self, name, student_id, course):
        self.name = name
        self.student_id = student_id
        self.course = course
    
    def display_student_rbh(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Course:", self.course)

student1_rbh = Student_rbh("Maria", "2023-001", "BSIS")
student1_rbh.display_student_rbh()
