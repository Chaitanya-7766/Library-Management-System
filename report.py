import os
from supabase import create_client, Client
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)

def report_top_borrowed_books(limit: int = 5):
    try:
        resp = sb.from_("borrow_records").select("book_id", count="exact").group("book_id").order("count", desc=True).limit(limit).execute()
        
        if not resp.data:
            print("No borrowing data available.")
            return
            
        print(f"\n Top {limit} Most Borrowed Books:")
        for entry in resp.data:
            book_id = entry["book_id"]
            borrow_count = entry["count"]
            book_resp = sb.table("books").select("title, author").eq("book_id", book_id).single().execute()
            book_data = book_resp.data
            if book_data:
                print(f"  - '{book_data['title']}' by {book_data['author']} (Borrowed {borrow_count} times)")
    except Exception as e:
        print(f" Error generating report: {e}")

def report_overdue_books(overdue_days: int = 14):
    try:
        overdue_date = datetime.now() - timedelta(days=overdue_days)
        resp = sb.table("borrow_records").select("members(name), books(title), borrow_date").is_("return_date", None).lte("borrow_date", overdue_date.isoformat()).execute()
        overdue_books = resp.data
        
        if not overdue_books:
            print("No overdue books found. 🎉")
            return
        
        print(f"\n Overdue Books (borrowed >{overdue_days} days ago):")
        for record in overdue_books:
            member_name = record["members"]["name"]
            book_title = record["books"]["title"]
            borrow_date = datetime.fromisoformat(record["borrow_date"].replace("Z", "")).strftime('%Y-%m-%d')
            print(f"  - Member: {member_name:<20} | Book: '{book_title:<30}' | Borrow Date: {borrow_date}")
    except Exception as e:
        print(f" Error generating report: {e}")

def report_books_per_member():
    try:
        resp = sb.from_("borrow_records").select("member_id", count="exact").group("member_id").order("count", desc=True).execute()

        if not resp.data:
            print("No borrowing data available.")
            return

        print("\n Total Books Borrowed Per Member:")
        for entry in resp.data:
            member_id = entry['member_id']
            borrow_count = entry['count']
            member_resp = sb.table("members").select("name").eq("member_id", member_id).single().execute()
            member_data = member_resp.data
            if member_data:
                print(f"  - {member_data['name']:<20}: {borrow_count} books")
    except Exception as e:
        print(f" Error generating report: {e}")

if __name__ == "__main__":
    print("\n--- Generating Reports ---")
    
    report_top_borrowed_books()
    
    report_overdue_books()
    
    report_books_per_member()