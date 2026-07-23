import json
import os

FICHIER_DONNEES = "bibliotheque.json"

def charger_livres():
    """Charge les livres depuis le fichier JSON. Renvoie une liste vide si le fichier n'existe pas ou est corrompu."""
    if not os.path.exists(FICHIER_DONNEES):
        return []

    try:
        with open(FICHIER_DONNEES, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        # Fichier vide ou mal formate -> on evite le crash
        return []

def sauvegarder_livres(livres):
    """Sauvegarde la liste des livres dans le fichier JSON."""
    with open(FICHIER_DONNEES, "w", encoding="utf-8") as f:
        json.dump(livres, f, ensure_ascii=False, indent=4)

def ajouter_livre(livres):
    """Demande les informations d'un livre, l'ajoute a la liste et sauvegarde."""
    print("\n--- AJOUTER UN LIVRE ---")

    titre = input("Titre du livre : ").strip().capitalize()
    auteur = input("Auteur : ").strip().capitalize()

    while True:
        annee_input = input("Annee de publication : ").strip()
        if annee_input.isdigit():
            annee = int(annee_input)
            break
        print("Erreur : Veuillez entrer une annee valide (ex: 1954).")

    categorie = input("Categorie (ex: Roman, Manga, SF) : ").strip().capitalize()

    nouveau_id = max([livre["id"] for livre in livres], default=0) + 1

    nouveau_livre = {
        "id": nouveau_id,
        "titre": titre,
        "auteur": auteur,
        "annee": annee,
        "categorie": categorie,
        "disponible": True
    }

    livres.append(nouveau_livre)
    sauvegarder_livres(livres)
    print(f"Le livre '{titre}' a ete ajoute avec succes (ID: {nouveau_id}).")

def afficher_livres(livres):
    """Affiche la liste complete des livres."""
    print("\n--- LISTE DE TOUS LES LIVRES ---")

    if not livres:
        print("Aucun livre enregistre dans la bibliotheque.")
        return

    for livre in livres:
        statut = "Disponible" if livre["disponible"] else "Emprunte"
        print(f"[{livre['id']}] {livre['titre']} - {livre['auteur']} ({livre['annee']}) | Genre : {livre['categorie']} | Statut : {statut}")

def afficher_livres_disponibles(livres):
    """Affiche uniquement les livres qui ont disponible == True."""
    print("\n--- LIVRES DISPONIBLES ---")

    disponibles = [livre for livre in livres if livre["disponible"]]

    if not disponibles:
        print("Aucun livre disponible actuellement.")
        return

    for livre in disponibles:
        print(f"[{livre['id']}] {livre['titre']} - {livre['auteur']} ({livre['annee']}) | Genre : {livre['categorie']}")

def emprunter_livre(livres):
    """Permet de modifier le statut d'un livre vers disponible = False."""
    print("\n--- EMPRUNTER UN LIVRE ---")
    id_input = input("Entrez l'ID du livre a emprunter : ").strip()

    if not id_input.isdigit():
        print("Erreur : ID invalide (veuillez entrer un nombre).")
        return

    livre_id = int(id_input)

    for livre in livres:
        if livre["id"] == livre_id:
            if not livre["disponible"]:
                print(f"Attention : Le livre '{livre['titre']}' est deja emprunte.")
            else:
                livre["disponible"] = False
                sauvegarder_livres(livres)
                print(f"Vous avez emprunte '{livre['titre']}'. Bonne lecture !")
            return

    print(f"Erreur : Aucun livre trouve avec l'ID {livre_id}.")

def rendre_livre(livres):
    """Permet de modifier le statut d'un livre vers disponible = True."""
    print("\n--- RENDRE UN LIVRE ---")
    id_input = input("Entrez l'ID du livre a rendre : ").strip()

    if not id_input.isdigit():
        print("Erreur : ID invalide (veuillez entrer un nombre).")
        return

    livre_id = int(id_input)

    for livre in livres:
        if livre["id"] == livre_id:
            if livre["disponible"]:
                print(f"Attention : Le livre '{livre['titre']}' est deja indique comme disponible dans la bibliotheque.")
            else:
                livre["disponible"] = True
                sauvegarder_livres(livres)
                print(f"Le livre '{livre['titre']}' a ete rendu avec succes.")
            return

    print(f"Erreur : Aucun livre trouve avec l'ID {livre_id}.")

def afficher_menu():
    print("\n=== GESTION DE LA BIBLIOTHEQUE ===")
    print("1. Afficher tous les livres")
    print("2. Afficher les livres disponibles")
    print("3. Ajouter un livre")
    print("4. Emprunter un livre")
    print("5. Rendre un livre")
    print("6. Quitter")

def main():
    livres = charger_livres()
    print(f"{len(livres)} livre(s) charge(s) depuis la base de donnees.")

    while True:
        afficher_menu()
        choix = input("\nChoisissez une option (1-6) : ").strip()

        if choix == "1":
            afficher_livres(livres)
        elif choix == "2":
            afficher_livres_disponibles(livres)
        elif choix == "3":
            ajouter_livre(livres)
        elif choix == "4":
            emprunter_livre(livres)
        elif choix == "5":
            rendre_livre(livres)
        elif choix == "6":
            print("\nAu revoir !")
            break
        else:
            print("\nOption invalide, veuillez choisir un nombre entre 1 et 6.")

if __name__ == "__main__":
    main()