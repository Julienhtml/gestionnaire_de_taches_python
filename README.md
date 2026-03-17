# ✅ Gestionnaire de tâches — Python

Un gestionnaire de tâches en terminal avec interface colorée, persistance des données et exécutable Windows.

---

## Fonctionnalités

- Ajouter une tâche
- Afficher toutes les tâches dans un tableau coloré
- Marquer une tâche comme terminée
- Supprimer une tâche
- Sauvegarde automatique dans un fichier JSON
- Gestion des erreurs de saisie
- Interface colorée avec Rich (vert = terminée, jaune = en cours)

---

## Technologies utilisées

- Python 3
- Module `json` — persistance des données
- Bibliothèque `Rich` — interface colorée dans le terminal

---

## Installation

**1. Cloner le dépôt**
```bash
git clone https://github.com/julienhtml/gestionnaire-taches.git
cd gestionnaire-taches
```

**2. Installer les dépendances**
```bash
pip install rich
```

**3. Lancer le programme**
```bash
python main.py
```

---

## Utilisation

Au lancement, un menu s'affiche :

```
1. Ajouter une tâche
2. Voir les tâches
3. Marquer comme terminée
4. Supprimer une tâche
5. Quitter
```

Les tâches sont automatiquement sauvegardées dans `taches.json` et rechargées au prochain lancement.

---

## Aperçu

```
        Liste des tâches
┌────┬─────────────────────┬───────────┐
│ N° │ Tâche               │ Statut    │
├────┼─────────────────────┼───────────┤
│ 1  │ Apprendre Python    │ Terminée  │
│ 2  │ Faire le quiz       │ En cours  │
│ 3  │ Mettre sur GitHub   │ En cours  │
└────┴─────────────────────┴───────────┘
```

---

## Exécutable Windows

Un fichier `.exe` peut être généré avec PyInstaller :

```bash
pip install pyinstaller
pyinstaller --onefile main.py
```

L'exécutable se trouve dans le dossier `dist/`.

---

## Auteur

**Julien Saulu** — Étudiant BTS SIO option SLAM  
📧 juliensaulu28170@gmail.com  
🌐 [Portfolio](https://julienhtml.github.io)  
💼 [LinkedIn](https://www.linkedin.com/in/julien-saulu-328a8a35b/)
