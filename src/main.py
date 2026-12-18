import sys
from pathlib import Path
from src.models import Backlog, SessionPoker, Fonctionnalite
from src.cli import (
    afficher_revelation,
    choisir_regle,
    saisir_joueurs,
    saisir_vote_masque,
)

from src.persistence import charger_partie, exporter_backlog_json, sauvegarder_partie
from src.rules import evaluer_votes


def main() -> None:
    chemin_sauvegarde = Path("sauvegarde.json")
    etat_repris = None

    if chemin_sauvegarde.is_file():
        choix = input("Une sauvegarde existe. Reprendre la partie ? (o/n) : ").strip().lower()
        if choix == "o":
            etat_repris = charger_partie(str(chemin_sauvegarde))

    if etat_repris:
        joueurs = etat_repris["joueurs"]
        session = SessionPoker(joueurs)
        regle = etat_repris["regle"]
        taches = [
            Fonctionnalite(id=item["id"], titre=item["titre"])
            for item in etat_repris["backlog"]
        ]
        backlog = Backlog(projet=etat_repris["projet"], fonctionnalites=taches)
        fonctionnalites_estimees = etat_repris["fonctionnalites_estimees"]
        index_depart = etat_repris["index_courant"]
        print(f"\n Reprise du projet : {backlog.projet} (règle : {regle})")
    else:
        joueurs = saisir_joueurs()
        session = SessionPoker(joueurs)
        regle = choisir_regle()
        try:
            backlog = Backlog.charger_depuis_fichier("exemples/backlog.json")
        except Exception as err:
            print(f"Erreur lors du chargement du backlog : {err}", file=sys.stderr)
            sys.exit(1)
        fonctionnalites_estimees = []
        index_depart = 0
        print(f"\nProjet actif : {backlog.projet}")

    try:
        backlog = Backlog.charger_depuis_fichier("exemples/backlog.json")
    except Exception as err:
        print(f"Erreur lors du chargement du backlog : {err}", file=sys.stderr)
        sys.exit(1)

    print(f"\nProjet actif : {backlog.projet}")

    fonctionnalites_estimees = []

    for index_courant in range(index_depart, len(backlog.fonctionnalites)):
        feature = backlog.fonctionnalites[index_courant]
        tour = 1
        while True:
            session.reinitialiser_votes()
            print(f"\n--- Fonctionnalité [{feature.id}] : {feature.titre} (Tour {tour}) ---")

            for joueur in session.joueurs:
                carte = saisir_vote_masque(joueur)
                session.enregistrer_vote(joueur, carte)

            afficher_revelation(session.votes_courants, feature, tour)

            votes_liste = list(session.votes_courants.values())
            # US-09 : Si TOUS les joueurs jouent 'cafe', on sauvegarde et on quitte proprement
            if all(v == "cafe" for v in votes_liste):
                backlog_dict = [
                    {"id": f.id, "titre": f.titre}
                    for f in backlog.fonctionnalites
                ]
                fichier_sauvegarde = sauvegarder_partie(
                    projet=backlog.projet,
                    regle=regle,
                    joueurs=session.joueurs,
                    fonctionnalites_estimees=fonctionnalites_estimees,
                    index_courant=index_courant,
                    backlog_fonctionnalites=backlog_dict,
                    chemin="sauvegarde.json",
                )
                print(f"\n Carte café jouée par tout le monde ! Partie sauvegardée dans : {fichier_sauvegarde}")
                return
            resultat = evaluer_votes(votes_liste, regle, tour)

            if resultat.statut == "valide":
                print(f"Fonctionnalité [{feature.id}] validée avec l'estimation : {resultat.valeur_retenue}")
                fonctionnalites_estimees.append({
                    "id": feature.id,
                    "titre": feature.titre,
                    "estimation": resultat.valeur_retenue
                })
                break

            print(" Pas de consensus (revote nécessaire). Discutez puis revotez !")
            tour += 1


    # Exporter le backlog estimé
    fichier_export = exporter_backlog_json(
        projet=backlog.projet,
        regle=regle,
        fonctionnalites_estimees=fonctionnalites_estimees,
        chemin="export_backlog.json"
    )
    print(f"Backlog estimé exporté dans {fichier_export}")
    if chemin_sauvegarde.is_file():
        chemin_sauvegarde.unlink()

if __name__ == "__main__":
    main()