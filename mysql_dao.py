import mysql.connector

class MySQLDAO:
    def __init__(self):
        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="boutique"
        )
        self.cursor = self.conn.cursor()
        self.creer_tables()

    def creer_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS produit (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(255),
            prix FLOAT
        )
        """)
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS client (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nom VARCHAR(255),
            email VARCHAR(255)
        )
        """)
        self.conn.commit()

    # -------- PRODUIT --------
    def ajouter_produit(self, nom, prix):
        self.cursor.execute(
            "INSERT INTO produit (nom, prix) VALUES (%s, %s)",
            (nom, prix)
        )
        self.conn.commit()

    def lister_produits(self):
        self.cursor.execute("SELECT * FROM produit")
        return self.cursor.fetchall()

    def modifier_prix_produit(self, produit_id, nouveau_prix):
        self.cursor.execute(
            "UPDATE produit SET prix=%s WHERE id=%s",
            (nouveau_prix, produit_id)
        )
        self.conn.commit()

    # -------- CLIENT --------
    def ajouter_client(self, nom, email):
        self.cursor.execute(
            "INSERT INTO client (nom, email) VALUES (%s, %s)",
            (nom, email)
        )
        self.conn.commit()

    def lister_clients(self):
        self.cursor.execute("SELECT * FROM client")
        return self.cursor.fetchall()

    def rechercher_client_par_email(self, email):
        self.cursor.execute(
            "SELECT * FROM client WHERE email=%s",
            (email,)
        )
        return self.cursor.fetchone()
