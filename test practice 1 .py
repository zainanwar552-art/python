class Book:
    def __init__(self, tittle):
        self.tittle = tittle
        self.avaliable = True


    def borrow(self):
        if self.avaliable:
            self.avaliable = False
            print("Book borrowed!")
        else:
            print("Book is not available.")


def return_book(self):
    self.avaliable = True
    print("Book came back to library")

    # create object b
    b1=Book("python programmmming")


    b1.borrowed()
    b1.return_book()
