class Student:
    def __init__(self,name,score):
        self.name = name
        self.score = score

    def Std_get(self):
        if self.score >= 50:
            print (f"You passed! Your score is {self.score}.")
            return True
        else :
            print (f"You did not pass. Your score is {self.score}.")
            return False

stu1 = Student("pakon",60)
stu1.Std_get()

stu2 = Student("kapon",49)
stu2.Std_get()