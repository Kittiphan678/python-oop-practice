# สร้างคลาส
class Employee:

    def detail(self,name,salary): # Method
        self.name = name
        self.salary = salary
        print(f"Hello {self.name}, your salary is : {self.salary}")

emp1 = Employee()
emp1.detail("Min",50000)

emp2 = Employee()
emp2.detail("Joko",35000)
