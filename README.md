# Quiz de culture numérique

## Contexte

Ce petit projet reprend des notions du cours de Culture numérique 3.
Le quiz se joue dans un terminal et contient huit questions vrai ou faux.

## Objectifs

- Réviser les systèmes d'exploitation, les logiciels libres, PowerShell et Git.
- Utiliser des boucles et des conditions en Python.
- Suivre les étapes du projet avec Git et GitHub.

## Fonctionnalités

Le programme affiche une question à la fois. On répond avec `v` pour vrai
ou `f` pour faux. Les majuscules sont acceptées.

Si on tape autre chose, le programme redemande une réponse sans retirer de point.
Une bonne réponse rapporte un point. En cas d'erreur, une courte explication
s'affiche. À la fin, le programme donne le score sur 8.

## Technologies utilisées

- Python 3 pour le quiz, sans bibliothèque supplémentaire.
- Git pour enregistrer les versions du projet.

## Lancer le quiz

Ouvrir un terminal dans le dossier du projet et taper cette commande.

```
python quiz.py
```

Sous Windows, on peut aussi utiliser `py quiz.py` si le lanceur Python est installé.
