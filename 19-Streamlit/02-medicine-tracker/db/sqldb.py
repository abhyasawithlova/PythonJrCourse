import sqlite3 as sql

class SQLDB:

    def __init__(self):
        print("Initializing database.")
        # Create table if it doesn't exist
        conn = sql.connect("./meddb.db")
        cursor = conn.cursor()
        cursor.execute("""
              CREATE TABLE IF NOT EXISTS medicines (
                med_name TEXT PRIMARY KEY,
                quantity INTEGER NOT NULL,
                expiredAt TEXT NOT NULL
            )
            """)
        conn.commit()
        conn.close()

    def fetch(self):
        # Create a new connection for each operation
        conn = sql.connect("./meddb.db")
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM medicines")
        medicines = cursor.fetchall()
        conn.close()
        print(f"Medicines list: {medicines}")
        return medicines

    def add(self, med_name, med_quantity, med_expire):
        print(f"Adding medicine {med_name} to inventory.")
        # Create a new connection for each operation
        conn = sql.connect("./meddb.db")
        cursor = conn.cursor()
        cursor.execute("""
                INSERT OR IGNORE INTO medicines (med_name, quantity, expiredAt) 
                VALUES (?, ?, ?)
            """, (med_name, med_quantity, med_expire))
        conn.commit()
        conn.close()

    
    def update(self, med_name, med_quantity):
        print(f"Updating medicine {med_name} in inventory.")
        # Create a new connection for each operation
        conn = sql.connect("./meddb.db")
        cursor = conn.cursor()
        cursor.execute("""
                UPDATE medicines set quantity = ? where med_name = ?
            """, (med_quantity, med_name))
        conn.commit()
        conn.close()

    def delete(self, med_name):
            print(f"Deleting medicine {med_name} from inventory.")
            # Create a new connection for each operation
            conn = sql.connect("./meddb.db")
            cursor = conn.cursor()
            cursor.execute("""
                    DELETE from medicines where med_name = ?
                """, (med_name,))
            conn.commit()
            conn.close()

sqlDb = SQLDB()