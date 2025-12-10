import sqlite3

DB_PATH = "dbContatos.db"

def resgatar():
    return sqlite3.connect(DB_PATH)

def criar_banco():
    db = resgatar()
    sql = db.cursor()
    sql.execute('''
        CREATE TABLE IF NOT EXISTS contatos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            celular TEXT NOT NULL,
            endereco TEXT,
            favorito INTEGER NOT NULL DEFAULT 0
        );
    ''')
    db.commit()
    db.close()