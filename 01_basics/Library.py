class Book:
    def __init__(self,title,author):
        self.title = title
        self.author =  author

    def get_info(self):
        print (f"Book : {self.title} By : {self.author}")

book1 = Book("แฮร์รี่ พอตเตอร์", "J.K. Rowling")
book2 = Book("เจ้าชายน้อย", "Antoine de Saint-Exupéry")

book1.get_info()
book2.get_info()

