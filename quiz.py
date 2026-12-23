print("Quiz de culture numérique")

questions = [
    ("La mémoire vive garde les données quand on éteint le PC.", "f"),
    ("Linux est un système d'exploitation.", "v"),
    ("Un logiciel gratuit est forcément libre.", "f"),
    ("On peut modifier le code d'un logiciel libre.", "v"),
]

score = 0

for question, solution in questions:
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

print("Score :", score, "/", len(questions))
