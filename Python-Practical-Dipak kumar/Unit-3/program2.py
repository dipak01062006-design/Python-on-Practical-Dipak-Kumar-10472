from datetime import datetime
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True

    @staticmethod
    def validate(isbn):
        return isbn.isdigit() and len(isbn) == 13

class Member:
    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name
        self.borrowed = []
        self.fine = 0

    def display_info(self):
        print(self.emp_id, self.name, self.borrowed, self.fine)

class Library:
    loan_days = 14

    def __init__(self):
        self.books = []
        self.logs = []

    @classmethod
    def set_days(cls, days):
        cls.loan_days = days

    def add_book(self, book):
        self.books.append(book)

    def search(self, keyword):
        for b in self.books:
            if keyword.lower() in b.title.lower() or keyword.lower() in b.author.lower():
                print(b.title, b.author, b.available)

    def issue(self, book, member):
        if book.available and len(member.borrowed) < 3:
            book.available = False
            member.borrowed.append(book)
            self.logs.append("Issued: " + book.title)
            print("Book issued")
        else:
            print("Book unavailable or borrowing limit reached")

    def return_book(self, book, member, days):
        if book in member.borrowed:
            fine = max(0, days - self.loan_days) * 5
            member.fine += fine
            member.borrowed.remove(book)
            book.available = True
            self.logs.append("Returned: " + book.title)
            print("Fine:", fine)
        else:
            print("Book not borrowed by member")

# Main Program
lib = Library()

b1 = Book("Python", "John", "1234567890123")
b2 = Book("Java", "James", "1234567890124")

m1 = Member(101, "Rahul")

lib.add_book(b1)
lib.add_book(b2)

while True:
    print("\n1.Search 2.Issue 3.Return 4.Member Info 5.Exit")
    try:
        ch = int(input("Enter choice: "))

        if ch == 1:
            lib.search(input("Enter title/author: "))

        elif ch == 2:
            isbn = input("Enter ISBN: ")
            if not Book.validate(isbn):
                print("Invalid ISBN")
                continue

            book = next((b for b in lib.books if b.isbn == isbn), None)
            if book:
                lib.issue(book, m1)
            else:
                print("Book not found")

        elif ch == 3:
            isbn = input("Enter ISBN: ")
            book = next((b for b in lib.books if b.isbn == isbn), None)
            if book:
                days = int(input("Days kept: "))
                lib.return_book(book, m1, days)
            else:
                print("Book not found")

        elif ch == 4:
            m1.display_info()

        elif ch == 5:
            print("Library closed")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Enter valid input!")
