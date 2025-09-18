from LibraryManagementSystem import Book, BorrowRecord, Member


class LibraryManager:
    def __init__(self, db):
        self.member = Member(db)
        self.book = Book(db)
        self.borrow = BorrowRecord(db)

    def run(self):
        while True:
            print("\n1. Add Member\n2. Add Book\n3. Borrow Book\n4. Return Book\n5. List Books\n6. Exit")
            choice = input("Enter choice: ")

            if choice == '1':
                name = input("Name: ")
                email = input("Email: ")
                print(self.member.add_member(name, email))

            elif choice == '2':
                title = input("Title: ")
                author = input("Author: ")
                category = input("Category: ")
                stock = int(input("Stock: "))
                print(self.book.add_book(title, author, category, stock))

            elif choice == '3':
                mid = int(input("Member ID: "))
                bid = int(input("Book ID: "))
                self.borrow.borrow_book(mid, bid)

            elif choice == '4':
                mid = int(input("Member ID: "))
                bid = int(input("Book ID: "))
                self.borrow.return_book(mid, bid)

            elif choice == '5':
                books = self.book.list_books()
                for b in books:
                    print(b)

            elif choice == '6':
                break
