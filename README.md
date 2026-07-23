# Gestion de Bibliothèque

Ce projet est un système simple de gestion de bibliothèque en ligne de commande, développé en Python. Il permet de gérer une collection de livres, de suivre leur disponibilité, et d'effectuer des opérations d'emprunt et de retour.

Les données de la bibliothèque sont stockées dans un fichier `bibliotheque.json`.

## Fonctionnalités

*   **Afficher tous les livres** : Liste l'ensemble des livres de la bibliothèque avec leur statut (Disponible ou Emprunté).
*   **Afficher les livres disponibles** : Ne montre que les livres actuellement disponibles pour l'emprunt.
*   **Ajouter un livre** : Ajoute un nouveau livre à la collection en demandant son titre, son auteur, son année de publication et sa catégorie.
*   **Emprunter un livre** : Marque un livre comme "Emprunté" en utilisant son ID.
*   **Rendre un livre** : Marque un livre comme "Disponible" en utilisant son ID.

## Comment l'utiliser

### Prérequis

*   Python 3

### Lancement du programme

1.  Clonez ce dépôt sur votre machine locale.
2.  Ouvrez un terminal et naviguez jusqu'au répertoire du projet.
3.  Exécutez la commande suivante :

    ```sh
    python main.py
    ```

4.  Suivez les instructions affichées dans le menu pour gérer la bibliothèque.

## Structure du projet

*   `main.py`: Le script principal contenant toute la logique de l'application.
*   `bibliotheque.json`: Le fichier de base de données (créé au premier ajout de livre) qui stocke les informations sur les livres au format JSON.
*   `.gitignore`: Fichier pour exclure les fichiers non nécessaires du suivi Git (environnement virtuel, caches, etc.).
