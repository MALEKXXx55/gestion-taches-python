taches = []
statuts = []


def ajouter_tache():
    tache = input("Donner une tâche : ")
    taches.append(tache)
    statuts.append("À faire")
    print("Tâche ajoutée avec succès !")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
    else:
        for i in range(len(taches)):
            print(i + 1, "-", taches[i], "|", statuts[i])


def rechercher_tache():
    recherche = input("Donner le nom de la tâche à rechercher : ")
    trouve = False

    for i, tache in enumerate(taches):
        if recherche.lower() in tache.lower():
            print(i + 1, "-", tache, "|", statuts[i])
            trouve = True

    if not trouve:
        print("Tâche introuvable.")


def modifier_tache():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
        return

    afficher_taches()

    numero = input("Donner le numéro de la tâche à modifier : ")

    if not numero.isdigit():
        print("Veuillez entrer un numéro valide.")
        return

    numero = int(numero)

    if 1 <= numero <= len(taches):
        nouveau_titre = input("Donner le nouveau titre : ")
        taches[numero - 1] = nouveau_titre
        print("Tâche modifiée avec succès !")
    else:
        print("Numéro de tâche invalide.")


def supprimer_tache():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
        return

    afficher_taches()

    numero = input("Donner le numéro de la tâche à supprimer : ")

    if not numero.isdigit():
        print("Veuillez entrer un numéro valide.")
        return

    numero = int(numero)

    if 1 <= numero <= len(taches):
        confirmation = input("Confirmer la suppression ? (oui/non) : ")

        if confirmation.lower() == "oui":
            taches.pop(numero - 1)
            statuts.pop(numero - 1)
            print("Tâche supprimée avec succès !")
        else:
            print("Suppression annulée.")
    else:
        print("Numéro de tâche invalide.")


def terminer_tache():
    if len(taches) == 0:
        print("Aucune tâche disponible.")
        return

    afficher_taches()

    numero = input("Donner le numéro de la tâche terminée : ")

    if not numero.isdigit():
        print("Veuillez entrer un numéro valide.")
        return

    numero = int(numero)

    if 1 <= numero <= len(taches):
        statuts[numero - 1] = "Terminée"
        print("Tâche marquée comme terminée !")
    else:
        print("Numéro de tâche invalide.")


while True:
    print("\n===== GESTION DES TACHES =====")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer une tâche comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_tache()

    elif choix == "2":
        afficher_taches()

    elif choix == "3":
        rechercher_tache()

    elif choix == "4":
        modifier_tache()

    elif choix == "5":
        supprimer_tache()

    elif choix == "6":
        terminer_tache()

    elif choix == "0":
        print("Au revoir !")
        break
    else:
        print("Choix invalide.")