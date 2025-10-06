import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def borrow_book(member_id, book_id):
    try:
        book_resp = sb.table("books").select("stock").eq("book_id", book_id).single().execute()
        book_data = book_resp.data
        if not book_data or book_data['stock'] <= 0:
            print(" Book not available or not found.")
            return

        sb.table("books").update({"stock": book_data['stock'] - 1}).eq("book_id", book_id).execute()
        
        payload = {"member_id": member_id, "book_id": book_id}
        sb.table("borrow_records").insert(payload).execute()
        
        print(" Book borrowed successfully.")
    except Exception as e:
        print(f" Borrow operation failed: {e}. You may need to manually fix stock.")

if __name__ == "__main__":
    member_id = int(input("Enter member ID: ").strip())
    book_id = int(input("Enter book ID to borrow: ").strip())
    
    borrow_book(member_id, book_id)