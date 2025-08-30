# todo_app_file.py

import os

FICHIER = "tasks.txt"  # Nom du fichier pour sauvegarder les tâches

# Charger les tâches depuis le fichier au démarrage
def charger_taches():
    if os.path.exists(FICHIER):
        with open(FICHIER, "r", encoding="utf-8") as f:
            return [line.strip() for line in f.readlines()]
    return []

# Sauvegarder les tâches dans le fichier
def sauvegarder_taches(taches):
    with open(FICHIER, "w", encoding="utf-8") as f:
        for tache in taches:
            f.write(tache + "\n")

taches = charger_taches()  # Liste des tâches existantes

def afficher_taches():
    if not taches:
        print("Aucune tâche pour le moment.")
    else:
        print("Liste des tâches :")
        for i, tache in enumerate(taches, start=1):
            print(f"{i}. {tache}")

def ajouter_tache():
    tache = input("Entrez la nouvelle tâche : ")
    taches.append(tache)
    sauvegarder_taches(taches)  # Sauvegarde immédiate
    print(f"Tâche '{tache}' ajoutée avec succès !")

def supprimer_tache():
    afficher_taches()
    if taches:
        try:
            num = int(input("Entrez le numéro de la tâche à supprimer : "))
            if 1 <= num <= len(taches):
                supprimee = taches.pop(num - 1)
                sauvegarder_taches(taches)  # Mise à jour du fichier
                print(f"Tâche '{supprimee}' supprimée avec succès !")
            else:
                print("Numéro invalide.")
        except ValueError:
            print("Veuillez entrer un nombre valide.")

def main():
    while True:
        print("\n--- MENU ---")
        print("1. Afficher les tâches")
        print("2. Ajouter une tâche")
        print("3. Supprimer une tâche")
        print("4. Quitter")
        choix = input("Choisissez une option : ")

        if choix == "1":
            afficher_taches()
        elif choix == "2":
            ajouter_tache()
        elif choix == "3":
            supprimer_tache()
        elif choix == "4":
            print("Au revoir 👋")
            break
        else:
            print("Option invalide, réessayez.")

if __name__ == "__main__":
    main()
