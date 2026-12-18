# Rétrospective

## Partie A : rétrospective de sprint (séance 3, une demi-page)

### Faits

| US prévues | US terminées | Points prévus | Points réalisés (vélocité) |
|---|---|---|---|
| 3 | 2 | 15 | 10 |

### Start / Stop / Continue

Chacun écrit **seul 1 idée par colonne**, puis mise en commun.

| Start (commencer à faire) | Stop (arrêter de faire) | Continue (continuer à faire) |
|---|---|---|
| Créer des branches pour séparer le travail | Rester coincé sur un même problème | Echanger un maximum pour continuer de savoir ce que l'autre à fait ou pas|
| Structurer clairement ce qu'on veut faire | Partir dans tout les sens | Ecrire les test unitaire avant le code

### Actions pour le sprint suivant (2 maximum)

| # | Action concrète et vérifiable | Comment saura-t-on qu'elle a été faite ? |
|---|---|---|
| 1 | Créer systématiquement une branche dédiée par US et vérifier avec `git branch` avant chaque commit. | Historique des Pull Requests sur GitHub. |
| 2 | Lancer `python -m pytest -v` et `python -m pdoc src -o site` en local avant chaque `git push`. | Tous les runs de la CI sur GitHub Actions passent au vert du premier coup avec la documentation généré. |

---

## Partie B : rétrospective de fin de projet (séance 4, 3 questions)

### 1. Estimation et réalité (3 US)

| US | Estimation (points) | Temps réel passé | Commentaire |
|---|---|---|---|
| US-05 règle de calcul| 13 | 20 | Plus rapide que prévu car nous voulions créer toute les règles de calcul possible alors que ce n'était pas nécéssaire |
| US-07 chargement backlog| 5 | 10 | Fonctionnalité rapide à mettre en place|
| US-06 re-vote immédiat| 20 | 15 | On a surestimé la difficulté de la fonctionnalité que l'on a mis en place finalement au sprint 2 étant donné qu'elle était nécéssaire pour faire fonctionner les règles de calcul|

Conclusion sur l'estimation en difficulté (2 lignes) : L'estimation immédiate dès le début a été très compliqué car je pense qu'on avait pas encore tout le squelette que l'on voulait pour l'application et des US qui nous semblait compliqué à mettre en place on finalement été facile et inversement.

### 2. Une pratique

Parmi la programmation par paires, les tests écrits avant le code, l'intégration continue et la revue croisée : **laquelle vous a été la plus utile, laquelle vous a le plus gênés ?** Pourquoi, avec un exemple précis de votre projet (3 lignes) :
Les tests écrits avant le code a été la plus utile et en même temps celle qui nous a le plus gênés. En effet écrire des tests "a l'aveugle" a été au premier abord compliqué car nous avions peur d'oublier certains cas mais finalement ce fut la plus utile car ça nous a forcer à chercher toutes les issues possible ce qui n'aurait pas forcement été le cas en ecrivant d'abord le code. Ainsi en écrivant le code après, nous avons tout de suite su si les tests passaient. 

### 3. L'IA

- Tâches où elle a fait gagner du temps, et tâches où elle en a fait perdre (d'après `AI_LOG.md`) :
- Nombre de propositions rejetées ou corrigées :
- Ce que nous ferions différemment :



https://github.com/solayyyy/ProjetCAPI/actions/runs/49339496369

