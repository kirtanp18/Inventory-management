

📦 Inventory Manager Pro
A robust, Python-based Command Line Interface (CLI) tool designed to manage warehouse stock using the Pandas library. This project demonstrates the full CRUD lifecycle, data persistence, and error handling.

🚀 Features
Real-time Inventory View: Displays the current status of all items in a clean, readable table format.

Low Stock Alerts: Automatically identifies and filters items with a quantity of less than 5.

Stock Updates: Allows users to update item quantities by ID with built-in validation.

Financial Valuation: Calculates the total monetary value of the entire warehouse (Price × Quantity).

Secure Deletion: Remove products from the database with a confirmation safety check.

Data Persistence: Automatically saves all changes back to the inventory.csv file.

🛠️ Technical Skills Demonstrated
Data Manipulation: Using pandas for filtering, dropping, and updating records.

File I/O: Reading from and writing to CSV files while maintaining data integrity.

Error Handling: Using try-except blocks to prevent crashes from invalid user inputs.

Logic Flow: Implementing a while loop menu system to handle multiple operations in one session.

Vectorized Math: Performing high-speed calculations across entire data columns.

📂 Project Structure
main.py: The core application logic and menu system.

inventory.csv: The database file storing ID, Product Name, Price, and Quantity.

📖 How to Use
Clone the Repository: Download the files to your local machine.

Prepare the Data: Ensure inventory.csv is in the same folder as main.py.

Run the App: ```bash
python main.py

Navigate the Menu: Use keys 1-6 to manage your inventory. Changes are saved automatically upon updating or deleting.

📝 Prerequisites
Python 3.x

Pandas Library (pip install pandas)



💡 Developer's Note
This project was built to simulate a real-world backend environment where data must be updated and saved permanently. By using Pandas, I ensured that the system can handle large datasets efficiently without sacrificing performance.