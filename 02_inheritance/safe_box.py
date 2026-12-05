class SafeBox:
    def __init__(self):
        self.__pin = "1234"
        self.__secret_item = "ทองคำแท่ง"

    def open_box(self, input_pin):
        if input_pin == self.__pin:
            print (f"เปิดเซฟสำเร็จ! สิ่งของข้างในคือ: {self.__secret_item}")
        else :
            print ("รหัสผ่านไม่ถูกต้อง")

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.__pin:
            self.__pin = new_pin
            print ("เปลี่ยนรหัสผ่านสำเร็จ")
        else :
            print ("รหัสผ่านไม่ถูกต้อง ไม่สามารถเปลี่ยนรหัสได้")


box1 = SafeBox()
box1.open_box("0000")

box1.change_pin("1234", "9999")
box1.open_box("9999")