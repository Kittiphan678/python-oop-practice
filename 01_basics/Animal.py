class Dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def bark(self):
        print (f"{self.name} เห่าว่า โฮ่งๆ!")

    def human_age(self):
        return self.age * 7

dog1 = Dog("ชิบะ",8)

dog1.bark()
print (f"อายุเทียบเท่าคน : {dog1.human_age()}")