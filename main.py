import pandas as pd
df=pd.read_csv("inventory.csv")
def show_menu():
    print("--------Inventory management--------")
    print("1.Show inventory status")
    print("2.Check low stock items")
    print("3.Update stock level")
    print("4.Show inventory evaluation")
    print("5.Delete product")
    print("6.Exit")

def show_inventory(df):
    print("Current inventory status")
    print(df)
def Check_low_stock(df):
    print("Displaying items with stock less than 5")
    print(df[df['Quantity']<5])
def Update_Stock_Level(df):
    i=int(input("Enter the id to change:"))
    new_val = int(input("Enter the new stock quantity: "))
    df.loc[df['ID']==i,'Quantity']=new_val
    print("Stock updated and saved successfully!")
    return df
def Inventory_evalutation(df):
    print("Showing overall evaluation of inventory")
    row_total=df['Price']*df['Quantity']
    grand_total=row_total.sum()
    print("Net evaluation:",grand_total)
def delete_product(df):
    d=int(input("Enter the product Id to delete:"))
    if df[df['ID']==d].empty:
        print("Invalid id")
    else:
        df.drop(df[df['ID']==d].index,inplace=True)
        print("Product deleted successfully!")
    return df
    
    import pandas as pd
import os

# --- INITIAL DATA LOAD ---
try:
    df = pd.read_csv("inventory.csv")
    # Clean column names immediately
    df.columns = df.columns.str.strip()
except FileNotFoundError:
    print("Error: inventory.csv not found! Please create the file first.")
    exit()

# --- FUNCTIONS ---
def show_menu():
    print("\n" + "="*30)
    print("  📦 INVENTORY MANAGER PRO 📦")
    print("="*30)
    print("1. View Full Inventory")
    print("2. Check Low Stock (<5)")
    print("3. Update Stock Level")
    print("4. Total Valuation Report")
    print("5. Delete Product (Admin)")
    print("6. Exit & Save")
    print("="*30)

def show_inventory(df):
    print("\n--- Current Inventory Status ---")
    if df.empty:
        print("Inventory is currently empty.")
    else:
        print(df.to_string(index=False)) # index=False makes it look cleaner

def Check_low_stock(df):
    low_stock = df[df['Quantity'] < 5]
    if low_stock.empty:
        print("\n✅ All items are well-stocked!")
    else:
        print("\n⚠️ WARNING: Low Stock Items:")
        print(low_stock.to_string(index=False))

def Update_Stock_Level(df):
    try:
        i = int(input("Enter the Product ID to update: "))
        if i in df['ID'].values:
            new_val = int(input(f"Enter new quantity for ID {i}: "))
            df.loc[df['ID'] == i, 'Quantity'] = new_val
            print("✔️ Stock updated in memory.")
            return df
        else:
            print("❌ Error: ID not found.")
            return df
    except ValueError:
        print("❌ Invalid input! Please use numbers only.")
        return df

def Inventory_evaluation(df):
    print("\n--- Financial Evaluation ---")
    total = (df['Price'] * df['Quantity']).sum()
    print(f"Net Inventory Value: ₹{total:,.2f}")

def delete_product(df):
    try:
        d = int(input("Enter the Product ID to delete: "))
        if not df[df['ID'] == d].empty:
            df = df.drop(df[df['ID'] == d].index)
            print(f"✔️ Product {d} deleted.")
            return df
        else:
            print("❌ Error: ID not found.")
            return df
    except ValueError:
        print("❌ Invalid input!")
        return df

# --- MAIN LOOP ---
while True:
    show_menu()
    choice = input("Select an option (1-6): ")

    if choice == '1':
        show_inventory(df)

    elif choice == '2':
        Check_low_stock(df)

    elif choice == '3':
        df = Update_Stock_Level(df)
        # We save immediately after updates for safety
        df.to_csv("inventory.csv", index=False)

    elif choice == '4':
        Inventory_evaluation(df)

    elif choice == '5':
        confirm = input("Are you sure you want to delete? (y/n): ").lower()
        if confirm == 'y':
            df = delete_product(df)
            df.to_csv("inventory.csv", index=False)

    elif choice == '6':
        df.to_csv("inventory.csv", index=False)
        print("💾 Progress saved to inventory.csv. Goodbye!")
        break

    else:
        print("🚫 Invalid choice. Please enter 1-6.")



