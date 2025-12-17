import sqlite3

class SQLiteDAO:
    def __init__(self, db_name="boutique.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.creer_tables()

    def creer_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS produit (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            prix REAL
        )
        """)
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS client (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nom TEXT,
            email TEXT
        )
        """)
        self.conn.commit()

    # -------- PRODUIT --------
    def ajouter_produit(self, nom, prix):
        self.cursor.execute(
            "INSERT INTO produit (nom, prix) VALUES (?, ?)",
            (nom, prix)
        )
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produit")
        return self.cursor.fetchall()

    def modifier_prix_produit(self, produit_id, nouveau_prix):
        self.cursor.execute(
            "UPDATE produit SET prix=? WHERE id=?",
            (nouveau_prix, produit_id)
        )
        self.conn.commit()

    # -------- CLIENT --------
    def ajouter_client(self, nom, email):
        self.cursor.execute(
            "INSERT INTO client (nom, email) VALUES (?, ?)",
            (nom, email)
        )
        self.conn.commit()

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM client")
        return self.cursor.fetchall()

    def rechercher_client_par_email(self, email):
        self.cursor.execute(
            "SELECT * FROM client WHERE email=?",
            (email,)
        )
        return self.cursor.fetchone()
