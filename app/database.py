import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent.parent / "shop.db"
def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY, name TEXT, price REAL)")
        conn.execute("INSERT OR IGNORE INTO products(id,name,price) VALUES (1,'Notebook',4.50),(2,'Pen',1.20),(3,'Bag',18.00)")
        conn.commit()
def get_connection():
    return sqlite3.connect(DB_PATH)
