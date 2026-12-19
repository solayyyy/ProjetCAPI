# AI_LOG.md : journal d'usage de l'IA

> À placer à la racine du dépôt. À remplir **au fil de l'eau**, pas en fin de projet. Une entrée par tâche (pas par message), en 5 lignes.
> Rappel : l'IA est autorisée pour le **code de production** et la **configuration d'outils** uniquement. Qui a fait la demande, les fichiers touchés et les commits se retrouvent dans l'historique Git : ne les recopiez pas.

## Outils utilisés (à remplir une fois)

| Outil | Modèle (si connu) | Mode (autocomplétion, chat, agent) |
|---|---|---|
| Gemini | Carbon | chat |
| Copilot |  | autocomplétion sur vscode |

Fichier d'instructions pour agent versionné (`CLAUDE.md`, `AGENTS.md`...) : <non>

## Entrées

### AAAA-MM-JJ : <tâche en une ligne> (US-xx)

- **Demande (résumé fidèle)** : <ce que vous avez demandé, avec le contexte fourni : fichiers, tests...>
- **Résultat** : <accepté tel quel / modifié / rejeté>
- **Ce que nous avons vérifié** : <tests lancés, lecture ligne à ligne, essai manuel...>
- **Ce que nous avons changé ou rejeté, et pourquoi** :

### 2026-11-8 : Architecture modulaire, configuration joueurs, backlog JSON et vote masqué (Sprint 1)

- **Demande (résumé fidèle)** : Aide à la structuration `src/` (`models.py`, `rules.py`, `cli.py`, `main.py`), au chargement du backlog JSON, à la configuration des joueurs et à la mise en place du vote masqué (`getpass`).
- **Résultat** : modifié
- **Ce que nous avons vérifié** : Tests manuels en ligne de commande (`python -m src.main`) et exécution des tests unitaires du moteur de règles (`tests/test_rules.py`).
- **Ce que nous avons changé ou rejeté, et pourquoi** : Adaptation des imports absolus (`from src...`) et ajustement des règles de validation pour correspondre exactement à notre table de décision (`rendus/R2.md`).

### 2026-12-14 : Mise en place et débogage du workflow CI (GitHub Actions)

- **Demande (résumé fidèle)** : Aide pour configurer `.github/workflows/tests.yml` et comprendre l'épinglage des actions par SHA.
- **Résultat** : modifié
- **Ce que nous avons vérifié** : Exécution du pipeline sur GitHub Actions, vérification de l'artefact `documentation` et du passage des tests.
- **Ce que nous avons changé ou rejeté, et pourquoi** : Correction du SHA de `actions/setup-python` après un échec du workflow et alignement de l'indentation YAML.

### 2026-12-18 : Implémentation de l'export JSON, de la sauvegarde et de la reprise (US-08, US-09, US-10)

- **Demande (résumé fidèle)** : Aide à la structuration de l'export JSON final du backlog, de la sauvegarde lors d'une carte `cafe` et de la reprise de session au démarrage dans `src/persistence.py` et `src/main.py`.
- **Résultat** : modifié
- **Ce que nous avons vérifié** : Essais local de `python -m src.main`.
- **Ce que nous avons changé ou rejeté, et pourquoi** : Adaptation des clés JSON et de la signature de `sauvegarder_partie` pour correspondre exactement à notre modèle de données.

### 2026-12-18 : Résolution de blocage Git (fichier `.MERGE_MSG.swp`) lors du merge

- **Demande (résumé fidèle)** : Explication de l'avertissement Vim `E325: Found a swap file` lors du merge de la branche US-10 dans `main`.
- **Résultat** : accepté tel quel
- **Ce que nous avons vérifié** : Suppression de l'ancien fichier `.swp`, finalisation du merge et vérification du `git push origin main`.
- **Ce que nous avons changé ou rejeté, et pourquoi** : Rien à modifier.




## Bilan (à compléter en séance 4, 3 lignes)

- Nombre d'entrées et de propositions rejetées ou corrigées : 4 entrées principales dont 3 modifiés
- Tâches où l'IA a fait gagner du temps : Toutes
- Tâches où l'IA a fait perdre du temps : Aucunes
