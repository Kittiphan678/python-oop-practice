class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def reset(self):
        self.count = 0

    def show(self):
        print (f"ตัวนับปัจจุบัน: {self.count}")

count1 = Counter()
for i in range (0,3):
    count1.increment()

count1.show()
count1.reset()
count1.show()