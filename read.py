import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)
def list_all_books():
    resp = sb.table("books").select("book_id, title, author, category, stock").order("title").execute()
    books = resp.data
    if not books:
        print("No books found.")
        return
    print("\n All Books in the Library:")
    for book in books:
        print(f"ID: {book['book_id']:<3} | Title: {book['title']:<30} | Author: {book['author']:<20} | Category: {book['category']:<15} | Stock: {book['stock']}")

def search_books(query, search_by='title'):
    resp = sb.table("books").select("book_id, title, author, category, stock").ilike(search_by, f"%{query}%").execute()
    books = resp.data
    if not books:
        print(f"No books found matching '{query}'.")
        return
    print(f"\n Search Results for '{query}' by {search_by}:")
    for book in books:
        print(f"ID: {book['book_id']:<3} | Title: {book['title']:<30} | Author: {book['author']:<20} | Category: {book['category']:<15} | Stock: {book['stock']}")

def show_member_details(member_id):
    member_resp = sb.table("members").select("name, email").eq("member_id", member_id).single().execute()
    member_data = member_resp.data
    if not member_data:
        print("Member not found.")
        return

    print(f"\n Member Details for '{member_data['name']}' (ID: {member_id}):")
    print(f"Email: {member_data['email']}")

    borrow_resp = sb.table("borrow_records").select("books(title, author), borrow_date, return_date").eq("member_id", member_id).order("borrow_date", desc=True).execute()
    borrowed_books = borrow_resp.data
    if not borrowed_books:
        print("No books currently borrowed.")
        return
    
    print("\n Borrowed Books:")
    for record in borrowed_books:
        title = record['books']['title']
        author = record['books']['author']
        status = "Returned" if record['return_date'] else "Borrowed"
        print(f"  - '{title}' by {author} | Status: {status}")

if __name__ == "__main__":
    print("\n--- Listing All Books ---")
    list_all_books()

    print("\n--- Searching for a Book ---")
    search_query = input("Enter a search query (title/author/category): ")
    search_books(search_query)

    print("\n--- Showing Member Details ---")
    member_id = int(input("Enter member ID: "))
    show_member_details(member_id)