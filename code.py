import json


#base shit
class student_management():
    def __init__(self, code, name, age, gender, course):
        self.code = code
        self.name = name
        self.age = age
        self.gender = gender
        self.course = course

    def to_dict(self):
        return {
            'code': self.code,
            'name': self.name,
            'age': self.age,
            'gender': self.gender,
            'course': self.course
        }


student = []

#as the name said ffs
def save_students_to_file(students, filename):
    with open(filename, 'w') as file:
        json.dump([student.to_dict() for student in students], file, indent=4)  

def load_students_from_file(filename):
    with open(filename, 'r') as file:
        students_data = json.load(file)
        return [student_management(**data) for data in students_data]
    
def add_student():
    input_code = int(input("Please enter your student code: "))

    for i in student:
        if input_code == i.code:
            print("The student has already exists.")
            return
        
    input_name = input("Student's name: ")
    input_age = int(input("Student's Age: "))
    input_gender = input("Student's gender: ")
    input_course = input("Student's course: ")

    new_student = student_management(input_code, input_name, input_age, input_gender, input_course)

    student.append(new_student)
    print("Student added successfully.")

#user interface
while True:
    select = int(input("Add student debug, just press 1"))

    if select == 1:
        add_student()