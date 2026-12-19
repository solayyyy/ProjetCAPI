# ADR-01 : <Choix du langage et de l'organisation du code>

> 8 à 12 lignes suffisent. ADR-01 : choix du langage et de l'organisation du code. ADR-02 : décisions sur les règles de validation.

- **Date** : 18/12/2026
- **Statut** : acceptée 
- **Auteurs** : Binôme B1_8
- **Liens** : <US, CA, lignes de la table de décision, issues, PR>

## Contexte
Dans le cadre de notre cours de Conception Agile de Projet Informatique, nous devions développer une application de Planning Poker.

## Options envisagées

1. **Interface graphique en Js** :meilleur rendu visuel, plus simple à exécuter qu'une commande Python dans un terminal / plus de problèmes liés aux tests automatisés, plus de temps de travail demandé.
2. **Autre langage** : choisir un écosystème riche et un peu plus adapté au web afin de fournir une meilleure expérience utilisateur / configuration plus lourde (les deux membres du groupe sont moins à l'aise avec ce type de langage).
3.**Python Ligne d ecommande CLI** : langage maîtrisé par les deux membres du groupe, plus simple à mettre en place / moins intuitif pour l'utilisateur et usage limité en version locale.

## Décision

L'option 3 a été retenue, car nous avons pu séparer clairement les fichiers en fonction de leur utilité, avec une arborescence assez claire des documents présents.

## Conséquences

- Positives : tests unitaires rapides et isolés sur le fichier `rules.py`, code lisible et facile à faire évoluer.
- **Négatives** (ce que l'on accepte de perdre) : le rendu visuel et un jeu à usage plus local.
- Ce qui nous ferait revenir sur cette décision : Disposer de plus de temps pour développer une interface web afin de permettre des parties à distance.
