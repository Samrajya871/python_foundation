from abc import ABC

class Person(ABC):
    def __init__(self):
        super().__init__()

    def get_role(self):
        pass

class Student(Person):
    def __init__(self):
        super().__init__()

    def get_role(self):
        return "STUDENT"

class Instructor(Person):
    def __init__(self):
        super().__init__()

    def get_role(self):
        return "INSTRUCTOR"

class Department:
    def __init__(self, dept_id, name):
        self.dept_id = dept_id
        self.name = name

        self.instructors= []
        self.courses = []

    def get_department(self, id):
        return ...

    def set_course(self,c):
        self.courses.append(c)


class Course:
    def __init__(self, course_id, title, dept_id):
        self.course_id = course_id
        self.title = title

        self.instructor_id = dept_id
        self.dept_id = None



c1 = Course(1, "Python", 12)

d_12 = Department.get_department(id=12)
d_12.set_course(c1)
