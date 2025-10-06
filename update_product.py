import os
from supabase import create_client, Client
from dotenv import load_dotenv
load_dotenv()
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
sb: Client = create_client(url, key)
def update_product(prod_id: int, new_price: int = None, new_stock: int = None):
    update_data = {}
    if new_price is not None:
        update_data["price"] = new_price
    if new_stock is not None:
        update_data["stock"] = new_stock
    
    if not update_data:
        return None 
    resp = sb.table("products").update(update_data).eq("prod_id", prod_id).execute()
    return resp.data
if __name__ == "__main__":
    pid = int(input("Enter product_id to update: ").strip())
    choice = input("Update price, stock, or both? ").strip().lower()
    
    price = None
    stock = None
    if "price" in choice or "both" in choice:
        price = int(input("Enter new price: ").strip())
    if "stock" in choice or "both" in choice:
        stock = int(input("Enter new stock: ").strip())
    updated = update_product(pid, price, stock)
    if updated:
        print("Updated:", updated)
    else:
        print("No product updated - check product_id or input.")
