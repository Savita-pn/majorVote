import sqlite3
import json

def view_database():
    """Simple database viewer"""
    conn = sqlite3.connect('Election.db')
    cursor = conn.cursor()
    
    # Get all table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    
    print("=== DATABASE TABLES ===")
    for table in tables:
        table_name = table[0]
        print(f"\n--- {table_name.upper()} ---")
        
        # Get table structure
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        print("Columns:", [col[1] for col in columns])
        
        # Get data
        cursor.execute(f"SELECT * FROM {table_name}")
        rows = cursor.fetchall()
        print(f"Records: {len(rows)}")
        
        # Show first 5 records
        for i, row in enumerate(rows[:5]):
            print(f"  {i+1}: {row}")
        
        if len(rows) > 5:
            print(f"  ... and {len(rows)-5} more records")
    
    conn.close()

if __name__ == "__main__":
    view_database()