from Database import Database
class Member:
    def __init__(self, db: Database):
        self.db = db

    def add_member(self, name, email):
        record = {"name": name, "email": email}
        return self.db.insert("members", record)

    def update_email(self, member_id, new_email):
        return self.db.update("members", {"member_id": member_id}, {"email": new_email})
    

    def delete_member(self, member_id):
        # Check borrowed books
        borrowed = self.db.select("borrow_records",
                                  filters=[{"column": "member_id", "value": member_id}])
        still_borrowed = [b for b in borrowed if b['return_date'] is None]
        if still_borrowed:
            print("Cannot delete member: borrowed books not returned.")
            return
        return self.db.delete("members", {"member_id": member_id})
