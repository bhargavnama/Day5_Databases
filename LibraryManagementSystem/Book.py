class Book:
    def __init__(self, db):
        self.db = db

    def add_book(self, title, author, category, stock):
        record = {"title": title, "author": author, "category": category, "stock": stock}
        return self.db.insert("books", record)

    def update_stock(self, book_id, stock):
        return self.db.update("books", {"book_id": book_id}, {"stock": stock})

    def delete_book(self, book_id):
        borrowed = self.db.select("borrow_records", filters=[{"column": "book_id", "value": book_id}])
        still_borrowed = [b for b in borrowed if b['return_date'] is None]
        if still_borrowed:
            print("Cannot delete book: copies still borrowed.")
            return
        return self.db.delete("books", {"book_id": book_id})

    def search_books(self, keyword):
        # Supabase doesn't have direct LIKE across multiple columns in one call,
        # so call three times or use rpc for complex queries.
        books = []
        books += self.sb.table("books").select("*").ilike("title", f"%{keyword}%").execute().data
        books += self.sb.table("books").select("*").ilike("author", f"%{keyword}%").execute().data
        books += self.sb.table("books").select("*").ilike("category", f"%{keyword}%").execute().data
        return books

    def list_books(self):
        return self.db.select("books")
