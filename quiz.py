print("Quiz de culture numérique")

# Chaque ligne contient la question, la réponse et une explication.
questions = [
    ("La mémoire vive garde les données quand on éteint le PC.", "f",
     "La mémoire vive se vide quand le PC est éteint."),
    ("Linux est un système d'exploitation.", "v",
     "Linux permet de gérer les programmes et le matériel."),
    ("Un logiciel gratuit est forcément libre.", "f",
     "Un logiciel gratuit peut interdire la modification de son code."),
    ("On peut modifier le code d'un logiciel libre.", "v",
     "Le logiciel libre donne le droit de modifier le code source."),
    ("Get-ChildItem affiche les fichiers et dossiers du répertoire courant.", "v",
     "Sans argument, Get-ChildItem liste le contenu du dossier courant."),
    ("Get-Content supprime un fichier.", "f",
     "Get-Content sert à lire le contenu du fichier."),
    ("La commande git push envoie les commits vers un dépôt distant.", "v",
     "Elle permet de partager les commits locaux avec le dépôt distant."),
    ("Il faut être connecté à Internet pour faire un commit Git.", "f",
     "Un commit est enregistré sur l'ordinateur, même hors ligne."),
]

score = 0

for question, solution, explication in questions:
    print()
    print(question)
    reponse = input("Vrai ou faux (v/f) ? ").strip().lower()

    # En cas de faute de frappe, on repose la même question.
    while reponse != "v" and reponse != "f":
        reponse = input("Tape v ou f : ").strip().lower()

    if reponse == solution:
        print("Bonne réponse !")
        score = score + 1
    else:
        print("Mauvaise réponse.")
        print(explication)

print("Score :", score, "/", len(questions))
