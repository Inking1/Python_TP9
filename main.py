from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO

def afficher_menu():
    print("\n--- MENU ---")
    print("1. Ajouter un produit")
    print("2. Lister les produits")
    print("3. Modifier prix produit")
    print("4. Ajouter un client")
    print("5. Lister les clients")
    print("6. Rechercher client par email")
    print("0. Quitter")


def main():
    choix = input("Base de données (sqlite/mysql) : ").lower()

    try:
        if choix == "sqlite":
            dao = SQLiteDAO()
        elif choix == "mysql":
            dao = MySQLDAO()
        else:
            print("Choix invalide")
            return
    except Exception as e:
        print("Erreur de connexion :", e)
        return

    while True:
        afficher_menu()
        action = input("Votre choix : ")

        try:
            if action == "1":
                nom = input("Nom du produit : ")
                prix = float(input("Prix : "))
                dao.ajouter_produit(nom, prix)

            elif action == "2":
                for p in dao.lister_produits():
                    print(p)

            elif action == "3":
                pid = int(input("ID produit : "))
                prix = float(input("Nouveau prix : "))
                dao.modifier_prix_produit(pid, prix)

            elif action == "4":
                nom = input("Nom client : ")
                email = input("Email : ")
                dao.ajouter_client(nom, email)

            elif action == "5":
                for c in dao.lister_clients():
                    print(c)

            elif action == "6":
                email = input("Email : ")
                client = dao.rechercher_client_par_email(email)
                print(client if client else "Client introuvable")

            elif action == "0":
                break

        except Exception as e:
            print("Erreur :", e)


if __name__ == "__main__":
    main()
