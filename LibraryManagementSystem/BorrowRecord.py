class BorrowRecord:
    def __init__(self, db):
        self.db = db

    def borrow_book(self, member_id, book_id):
        # Check stock
        book = self.db.select("books", filters=[{"column": "book_id", "value": book_id}])
        if not book or book[0]['stock'] <= 0:
            print("Book not available.")
            return

        # Insert borrow record
        self.db.insert("borrow_records", {"member_id": member_id, "book_id": book_id})
        # Update stock
        self.db.update("books", {"book_id": book_id}, {"stock": book[0]['stock'] - 1})
        print("Book borrowed successfully.")

    def return_book(self, member_id, book_id):
        # Update borrow record return_date
        self.db.update("borrow_records",
                       {"member_id": member_id, "book_id": book_id, "return_date": None},
                       {"return_date": "now()"})  # Use a Postgres RPC or handle in Python with datetime.now()
        # Update stock +1
        book = self.db.select("books", filters=[{"column": "book_id", "value": book_id}])
        self.db.update("books", {"book_id": book_id}, {"stock": book[0]['stock'] + 1})
        print("Book returned successfully.")
