import grade
from datetime import date
import threading
import time
import random
class student:
    def __init__(self,roll_no,name):
        self.roll_no = roll_no
        self.name = name

    def display(self):
        print("roll_no",self.roll_no)
        print("name",self.name)

s1=student(1,'mayuri')
s1.display()            

class setMarks:
    def __init__(self):
        self.marks= 0
    def get_marks(self):
        return self.marks
    def set_marks(self,marks):
        if marks <0 or marks>100:
            raise ValueError ("marks between 0 and 100")
        self.marks=marks

    def calculate_marks(self):
        return grade.get_grade(self.marks) 
#  Delegation (setMarks delegates grade lookup to GradeService)   
class GradeService:

    def fetch_grade(self, marks):
        return grade.get_grade(marks)                 

service = GradeService()

s2 = setMarks()
try:
    s2.set_marks(90)
    print("marks",s2.get_marks()) 
    print("grade",s2.calculate_marks())
    s2.set_marks(150)
except ValueError as e:
    print("error",e)  


# class Department:
#     def __init__(self):
#         self.students= []
#     def add_std(self,student):
#         self.students.append(student)
# dept=Department()
# dept.add_std(s1)
# print("count",len(dept.students))        

admission_date=date.today()
print("admission",admission_date)

rand_roll = random.randint(100, 999)  # random number for roll/token
print("random roll_no", rand_roll)

class bgrade():
    def get_grade(self,marks):
        return grade.get_grade(marks)

class mgrade(bgrade):
    def get_grade(self,marks):
        if marks > 90:
            return "A+"
        return grade.get_grade(marks)

mg=mgrade()
print("grade",mg.get_grade(96))   

def report():
    print("report in process")
    time.sleep(2)
    print("report is ready")
t=threading.Thread(target=report)
t.start()
t.join()    
        
            

