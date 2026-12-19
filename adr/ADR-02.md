# ADR-02 : <Décisions sur les règles de validation>

> 8 à 12 lignes suffisent. ADR-01 : choix du langage et de l'organisation du code. ADR-02 : décisions sur les règles de validation.

- **Date** : 19/12/2026
- **Statut** : acceptée
- **Auteurs** : Binôme B1_8
- **Liens** : US-04, US-05, CA-04.1 à CA-05.5, lignes 1 à 8 de `R2.md`, `src/rules.py`

## Contexte

Lors de la conception du plannnig poker nous devion gérer différentes règles, le 1er tour a l'hunanimité, la gestion des égalités en majorité et d'autre règle de calcul, le rôle des cartes speciales
## Options envisagées

1. **La règle strict** : unanimité obligatoire, garantit forcement un accord entre les utilisateurs/ rallongement de la partie 
2. **Majorité** : Debloque plus rapidement les votes au deuxième tour / risque plus fréquent d'égaliter qui donc déclenche un autre vote
3.**Médiane** : rapide et moins moins sensible aux valeurs fortes / retient la carte supérieure en cas de nombre pair de joueurs, aucune discussion
4. **Carte ?** : Déclenche un temps de parole en cas de désaccord / peut ralentir le jeu si les utilisateurs n'ont pas beaucoup de temps de réunion pour leur sprint.

## Décision

Les options retenues sont les 1, 2 et 3, car nous avons choisi de demander à l'utilisateur, en début de partie, quelle règle il souhaite utiliser.

## Conséquences

- **Positives** : les temps de pause améliorent la discussion dans l'équipe ; les règles sont faciles à retenir et à employer.

- **Négatives (ce que l'on accepte de perdre)** : certaines fonctionnalités peuvent demander plusieurs tours avant de montrer un réel ajout.

- **Ce qui nous ferait revenir sur cette décision** : si l'on devait limiter le nombre de tours, nous changerions de mode de fonctionnement.