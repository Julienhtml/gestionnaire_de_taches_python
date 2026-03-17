import json
from rich.console import Console
from rich.table import Table

console = Console()


menu = "1.Ajouter une tâche\n2.Voir les tâches\n3.Marquer comme terminée\n4.Supprimer une tâche\n5.Quitter"
taches = []
choix = 0

def sauvegarder_taches():
    with open("taches.json", "w", encoding="utf-8") as f:
        json.dump(taches, f)


def ajouter_tache():
    tache = input("Entrez la tâche à ajouter: ")
    taches.append({"nom": tache, "faite": False})
    console.print("[green]Tâche ajoutée![/green]")
    sauvegarder_taches()


def afficher_taches():
    table = Table(title="Liste des tâches")
    table.add_column("N°")
    table.add_column("Tâche")
    table.add_column("Statut")
    for i, tache in enumerate(taches):
        status = "[green]Terminée[/green]" if tache["faite"] else "[yellow]En cours[/yellow]"
        table.add_row(f"{i + 1}", tache["nom"], status)
    console.print(table)

def marquer_terminee():
    afficher_taches()
    index = int(input("Entrez le numéro de la tâche à marquer comme terminée: ")) - 1
    if 0 <= index < len(taches):
        taches[index]["faite"] = True
        sauvegarder_taches()
    else:
        console.print("[red]Numéro de tâche invalide.[/red]")
        

def supprimer_tache():
    afficher_taches()
    index = int(input("Entrez le numéro de la tâche à supprimer: ")) - 1
    if 0 <= index < len(taches):
        del taches[index]
        console.print("[red]Tâche supprimée![/red]")
        sauvegarder_taches()
    else:
        console.print("[red]Numéro de tâche invalide.[/red]")
    

def charger_taches():
    global taches
    try:
        with open("taches.json", "r", encoding="utf-8") as f:
            taches = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        taches = []
        print("Aucune tâche sauvegardée trouvée. Démarrage avec une liste vide.")


charger_taches()

while choix != 5:
    print(menu)
    try:
        choix = int(input("Choisissez une option: "))
    except ValueError:
        console.print("[red]Veuillez entrer un nombre valide.[/red]")
        continue
    if choix == 1: 
        ajouter_tache()
    elif choix == 2:
        afficher_taches()
    elif choix == 3:        
        marquer_terminee()
    elif choix == 4:
        supprimer_tache()