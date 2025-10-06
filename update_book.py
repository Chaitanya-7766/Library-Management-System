import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def update_book_stock(book_id, new_stock):
    payload = {"stock": new_stock}
    resp = sb.table("books").update(payload).eq("book_id", book_id).execute()
    if resp.data:
        print(f" Book ID {book_id} stock updated to {new_stock}.")
    else:
        print(f" No book found with that ID or an error occurred.")

def update_member_email(member_id, new_email):
    payload = {"email": new_email}
    resp = sb.table("members").update(payload).eq("member_id", member_id).execute()
    if resp.data:
        print(f" Member ID {member_id}'s email updated to '{new_email}'.")
    else:
        print(f" No member found with that ID or an error occurred.")

if __name__ == "__main__":
    print("\n--- Updating Book Stock ---")
    book_id_to_update = int(input("Enter book ID to update stock: ").strip())
    new_stock_value = int(input("Enter new stock value: ").strip())
    update_book_stock(book_id_to_update, new_stock_value)

    print("\n--- Updating Member Email ---")
    member_id_to_update = int(input("Enter member ID to update email: ").strip())
    new_email_value = input("Enter new email address: ").strip()
    update_member_email(member_id_to_update, new_email_value)