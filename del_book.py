import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def delete_member(member_id):
    borrowed_resp = sb.table("borrow_records").select("record_id").eq("member_id", member_id).is_("return_date", None).execute()
    if borrowed_resp.data:
        print(" Cannot delete member. They have unreturned books.")
        return

    delete_resp = sb.table("members").delete().eq("member_id", member_id).execute()
    if not delete_resp.data:
        print(" No member found with that ID.")
    else:
        print(f" Member ID {member_id} deleted successfully.")

def delete_book(book_id):
    borrowed_resp = sb.table("borrow_records").select("record_id").eq("book_id", book_id).is_("return_date", None).execute()
    if borrowed_resp.data:
        print(" Cannot delete book. It is currently borrowed by a member.")
        return
    
    delete_resp = sb.table("books").delete().eq("book_id", book_id).execute()
    if not delete_resp.data:
        print(" No book found with that ID.")
    else:
        print(f" Book ID {book_id} deleted successfully.")

if __name__ == "__main__":
    print("\n--- Delete Member ---")
    member_id_to_delete = int(input("Enter member ID to delete: ").strip())
    delete_member(member_id_to_delete)

    print("\n--- Delete Book ---")
    book_id_to_delete = int(input("Enter book ID to delete: ").strip())
    delete_book(book_id_to_delete)