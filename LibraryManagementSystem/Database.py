# db_config.py
import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

class Database:
    def __init__(self):
        url = os.getenv("SUPABASE_URL")
        key = os.getenv("SUPABASE_KEY")
        self.sb: Client = create_client(url, key)

    # Generic select
    def select(self, table, filters=None):
        q = self.sb.table(table).select("*")
        if filters:
            for f in filters:
                q = q.eq(f['column'], f['value'])
        return q.execute().data

    # Insert record(s)
    def insert(self, table, record: dict):
        return self.sb.table(table).insert(record).execute().data

    # Update record(s)
    def update(self, table, match_dict: dict, update_dict:  dict):
        q = self.sb.table(table).update(update_dict)
        for col, val in match_dict.items():
            q = q.eq(col, val)
        return q.execute().data

    # Delete record(s)
    def delete(self, table, match_dict):
        q = self.sb.table(table).delete()
        for col, val in match_dict.items():
            q = q.eq(col, val)
        return q.execute().data
