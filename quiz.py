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
