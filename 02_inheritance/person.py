class Person:
    def __init__(self,name,age):
        self.name = name
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if new_age >= 0:
            self.__age = new_age
            print ("อัปเดตอายุสำเร็จ")
        else :
            print ("กรอกอายุผิดและอายุห้ามติดลบ")


p1 = Person("ต้น", 25)
print(f"อายุปัจจุบัน: {p1.get_age()} ปี")
p1.set_age(-5)
p1.set_age(30)
print(f"อายุใหม่: {p1.get_age()} ปี")