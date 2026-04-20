import pandas as pd
import matplotlib.pyplot as plt
import os

# --- 1. INITIAL DATA LOAD ---
try:
    df = pd.read_csv("inventory.csv")
    df.columns = df.columns.str.strip() # Cleans up any hidden spaces
except FileNotFoundError:
    print("Error: inventory.csv not found!")
    exit()

# --- 2. FUNCTIONS ---

def show_menu():
    print("\n" + "="*30)
    print("   📦 INVENTORY MANAGER 📦")
    print("="*30)
    print("1. View Full Inventory")
    print("2. Check Low Stock (<5)")
    print("3. Update Stock Level")
    print("4. Total Valuation Report")
    print("5. Delete Product")
    print("6. Exit & Save")
    print("7. Stock Level Bar Chart")
    print("="*30)

def show_inventory(df):
    print("\n--- Current Inventory Status ---")
    print(df.to_string(index=False))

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
            print("✔️ Stock updated.")
        else:
            print("❌ Error: ID not found.")
    except ValueError:
        print("❌ Invalid input!")
    return df

def Inventory_evaluation(df):
    print("\n--- Financial Evaluation ---")
    total = (df['Price'] * df['Quantity']).sum()
    print(f"Net Inventory Value: ₹{total:,.2f}")

def delete_product(df):
    try:
        d = int(input("Enter the Product ID to delete: "))
        if d in df['ID'].values:
            df = df.drop(df[df['ID'] == d].index)
            print(f"✔️ Product {d} deleted.")
        else:
            print("❌ Error: ID not found.")
    except ValueError:
        print("❌ Invalid input!")
    return df

def stock_level_barchart(df):
    # This is the "Real Way" to handle different colors without 'ambiguity' errors.
    # It creates a list of colors row-by-row.
    # If Quantity is less than 10 (changing to 10 so your screenshot bars turn red), 
    # use 'red', otherwise use 'green'.
    bar_colors = ['red' if q < 10 else 'green' for q in df['Quantity']]
    
    plt.bar(df['Product_Name'], df['Quantity'], color=bar_colors)
    
    plt.title("Stock status")
    plt.xlabel("Stock update")
    plt.ylabel("Stock quantity")
    plt.show()

# --- 3. MAIN LOOP ---
while True:
    show_menu()
    choice = input("Select an option (1-7): ")

    if choice == '1':
        show_inventory(df)
    elif choice == '2':
        Check_low_stock(df)
    elif choice == '3':
        df = Update_Stock_Level(df)
        df.to_csv("inventory.csv", index=False)
    elif choice == '4':
        Inventory_evaluation(df)
    elif choice == '5':
        confirm = input("Are you sure? (y/n): ").lower()
        if confirm == 'y':
            df = delete_product(df)
            df.to_csv("inventory.csv", index=False)
    elif choice == '6':
        df.to_csv("inventory.csv", index=False)
        print("💾 Progress saved. Goodbye!")
        break
    elif choice == '7':
        stock_level_barchart(df)
    else:
        print("🚫 Invalid choice. Please enter 1-7.");
