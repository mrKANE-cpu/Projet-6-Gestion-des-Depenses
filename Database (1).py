import sqlite3
db_name = "depenses.db"

def get_connection():
    conn = sqlite3.connect(db_name)
    return conn
def table_dep():
    conn=get_connection()
    cursor = conn.cursor()
    cursor.execute('''
            CREATE TABLE IF NOT EXISTS depenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            montant REAL NOT NULL,
            categorie TEXT NOT NULL,
            description TEXT,
            date TEXT NOT NULL)
            ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS categories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT UNIQUE NOT NULL,
            couleur TEXT DEFAULT '#A29BFE')
    ''')
    
    cursor.execute("SELECT COUNT(*) FROM categories")
    if cursor.fetchone()[0] == 0:
                categories_defaut = ['Alimentation','Transport','Loisirs','Santé','Logement','Éducation','Vêtements','Autres'
                ] 
                cursor.executemany(
                    "INSERT INTO categories (nom) VALUES (?)", 
                    categories_defaut
                )
            
   
    conn.commit()
    conn.close()