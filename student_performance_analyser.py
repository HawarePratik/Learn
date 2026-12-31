"""
Requirements:
- Accept marks for multiple students.
- Calculate each student's average.
- Find the highest-scoring student.
- Calculate subject-wise averages.
- Identify students scoring below a threshold.
Use functions and classes to organise your program.
"""

class Marks:
    def __init__(self, english_marks, math_marks, physics_marks):
        self.english_marks = english_marks
        self.math_marks = math_marks
        self.physics_marks = physics_marks

    def get_avg(self):
        return (self.english_marks + self.math_marks + self.physics_marks) / 3
    
    def get_sum(self):
        return (self.english_marks + self.math_marks + self.physics_marks)


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        return self.marks.get_avg()
    
    def get_total_marks(self):
        return self.marks.get_sum()
    
def get_highest_scoring_student(students):
    if not students:
        return None
    
    max_score = students[0].get_total_marks()
    topper = students[0]

    for student in students:
        total_marks =  student.get_total_marks()
        if total_marks > max_score:
            max_score = total_marks
            topper = student

    return topper

def get_subject_averages(students):
    if not students:
        return []
    
    num_students = len(students)
    english_total_marks = 0
    math_total_marks = 0
    physics_total_marks = 0

    for student in students:
        english_total_marks += student.marks.english_marks
        math_total_marks += student.marks.math_marks
        physics_total_marks += student.marks.physics_marks

    return english_total_marks / num_students , math_total_marks / num_students , physics_total_marks / num_students

def get_students_below_threshold(students, threshold):
    if not students:
        return []
    
    students_below_threshold = list()

    for student in students:
        if student.get_total_marks() < threshold:
            students_below_threshold.append(student)

    return students_below_threshold

def process_record(string):
    tokens = string.split(",")
    marks = Marks(int(tokens[1]), int(tokens[2]), int(tokens[3]))
    student = Student(tokens[0], marks)

    return student

if __name__ == "__main__":
    students_list = list()

    while True:
        record = input("Enter name of student followed by marks. All values should be comma separated. Eg: student_name, english_marks, math_marks, physics_marks \n")
        if record == "stop":
            break
        students_list.append(process_record(record))

    print("Average marks of each student")
    for student in students_list:
        print(f"{student.name} : {student.get_avg()}")

    print("Highest scoring student")
    if students_list:
        print(get_highest_scoring_student(students_list).name)

    print("Average english, math, and physics marks")
    print(get_subject_averages(students_list))

    threshold = int(input("Enter threshold \n"))
    print(f"Students scoring below {threshold} are")
    students_below_threshold = get_students_below_threshold(students_list, threshold)
    for student in students_below_threshold:
        print(student.name)




