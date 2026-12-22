class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(f"{self.title} has been borrowed.")
        else:
            print(f"{self.title} is already borrowed.")

    def return_book(self):
            if self.is_borrowed == True:
                self.is_borrowed = False
                print(f"{self.title} has been returned.")
            else:
                print(f"{self.title} was not borrowed.")

    def display(self):
            print("Title:", self.title)
            print("Author:", self.author)

            if self.is_borrowed:
                print("Status: Borrowed")
            else:
                print("Status: Available")

book1 = Book("To Kill a Mockingbird", "Harper Lee")
book2 = Book("1984", "George Orwell")
book3 = Book("Pride and Prejudice", "Jane Austen")

print("Library Books")
book1.display()
book2.display()
book3.display()

print("\nBorrowing Books")
book1.borrow()
book2.borrow()
book3.borrow()

print("\nReturning Books")
book1.return_book()
book2.return_book()
book3.return_book()

print("\nLibrary Books After Borrowing and Returning")
book1.display()
book2.display()
book3.display()