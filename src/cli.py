import getpass
from src.models import CARTES_VALIDEES, Backlog, Fonctionnalite, SessionPoker


def saisir_joueurs() -> list[str]:
    print("=== Configuration de la session ===")
    while True:
        try:
            nb = int(input("Nombre de joueurs : ").strip())
            if nb > 0:
                break
            print("Erreur : Il faut au moins 1 joueur.")
        except ValueError:
            print("Erreur : Entrez un entier valide.")

    pseudos = []
    for i in range(1, nb + 1):
        while True:
            pseudo = input(f"Pseudo du joueur {i} : ").strip()
            if not pseudo:
                print("Le pseudo ne peut pas être vide.")
            elif pseudo in pseudos:
                print("Ce pseudo est déjà pris.")
            else:
                pseudos.append(pseudo)
                break
    return pseudos


def choisir_regle() -> str:
    regles_valides = ["strict", "majorite", "mediane"]
    while True:
        choix = input(f"Choisissez la règle de validation ({'/'.join(regles_valides)}) : ").strip().lower()
        if choix in regles_valides:
            return choix
        print("Règle invalide.")


def saisir_vote_masque(pseudo: str) -> str:
    prompt = f"[{pseudo}] Choisissez une carte ({'/'.join(CARTES_VALIDEES)}) : "
    while True:
        try:
            valeur = getpass.getpass(prompt=prompt).strip()
        except Exception:
            valeur = input(prompt).strip()

        if valeur in CARTES_VALIDEES:
            return valeur
        print(f"Carte invalide. Valeurs possibles : {', '.join(CARTES_VALIDEES)}")


def afficher_revelation(votes: dict[str, str], feature: Fonctionnalite, tour: int) -> None:
    print("\n" + "=" * 50)
    print(f"Tour {tour} - Révélation des votes pour [{feature.id}] {feature.titre}")
    print("=" * 50)
    for pseudo, carte in votes.items():
        print(f"• {pseudo:15} : {carte}")
    print("-" * 50)