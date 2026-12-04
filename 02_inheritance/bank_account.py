class BankAccount:
    def __init__(self,owner,initial_balance):
        self.owner = owner
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print (f"ฝากเงิน : {amount} บาท สำเร็จ")
        else:
            print ("จำนวนเงินฝากต้องมากกว่า 0")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print (f"ถอนเงิน : {amount} บาท สำเร็จ")
        else:
            print ("ยอดเงินไม่เพียงพอหรือจำนวนเงินไม่ถูกต้อง")

    def get_balance(self):
        return self.__balance

acc1 = BankAccount("ต้น", 1000)
acc1.deposit(500)

acc1.withdraw(2000)
acc1.withdraw(300)

print(f"ยอดเงินคงเหลือของ {acc1.owner}: {acc1.get_balance()} บาท")