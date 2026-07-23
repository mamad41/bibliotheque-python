import json

def afficher_menu():
    print("\n=== GESTION DE LA BIBLIOTHÈQUE ===")
    print("1. Afficher tous les livres")
    print("2. Afficher les livres disponibles")
    print("3. Ajouter un livre")
    print("4. Emprunter un livre")
    print("5. Rendre un livre")
    print("6. Quitter")

def main():
    while True:
        afficher_menu()
        choix = input("\nChoisissez une option (1-6) : ").strip()

        if choix == "1":
            print("\n[Option 1 : En cours de développement...]")
        elif choix == "2":
            print("\n[Option 2 : En cours de développement...]")
        elif choix == "3":
            print("\n[Option 3 : En cours de développement...]")
        elif choix == "4":
            print("\n[Option 4 : En cours de développement...]")
        elif choix == "5":
            print("\n[Option 5 : En cours de développement...]")
        elif choix == "6":
            print("\nAu revoir ! 👋")
            break
        else:
            print("\n❌ Option invalide, veuillez choisir un nombre entre 1 et 6.")

# Point d'entrée du programme
if __name__ == "__main__":
    main()