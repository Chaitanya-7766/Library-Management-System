import os
from supabase import create_client, Client
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def return_book(member_id, book_id):
    try:
        record_resp = sb.table("borrow_records").select("record_id").eq("member_id", member_id).eq("book_id", book_id).is_("return_date", None).order("borrow_date", desc=True).single().execute()
        record_data = record_resp.data
        if not record_data:
            print(" No unreturned borrow record found for this member and book.")
            return

        sb.table("borrow_records").update({"return_date": datetime.now().isoformat()}).eq("record_id", record_data['record_id']).execute()
        
        book_stock_resp = sb.table("books").select("stock").eq("book_id", book_id).single().execute()
        current_stock = book_stock_resp.data['stock']
        sb.table("books").update({"stock": current_stock + 1}).eq("book_id", book_id).execute()
        
        print(" Book returned successfully.")
    except Exception as e:
        print(f" Return operation failed: {e}. You may need to manually fix stock or records.")

if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    book_id = int(input("Enter book ID to return: ").strip())
    
    return_book(member_id, book_id)