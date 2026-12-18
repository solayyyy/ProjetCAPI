from src.persistence import sauvegarder_partie, charger_partie

def test_sauvegarder_et_charger_partie(tmp_path):
    # Arrange
    projet = "Test Projet"
    regle = "strict"
    joueurs = ["Lilou", "Léane"]
    fonctionnalites_estimees = [{"id": "F1", "titre": "Fonctionnalité 1", "estimation": "5"}]
    index_courant = 0
    backlog_fonctionnalites = [{"id": "F1", "titre": "Fonctionnalité 1"}, {"id": "F2", "titre": "Fonctionnalité 2"}]
    chemin_sauvegarde = tmp_path / "sauvegarde_test.json"

    # Act
    sauvegarder_partie(projet, regle, joueurs, fonctionnalites_estimees, index_courant, backlog_fonctionnalites, str(chemin_sauvegarde))
    etat_charge = charger_partie(str(chemin_sauvegarde))

    # Assert
    assert etat_charge["projet"] == projet
    assert etat_charge["regle"] == regle
    assert etat_charge["joueurs"] == joueurs
    assert etat_charge["fonctionnalites_estimees"] == fonctionnalites_estimees
    assert etat_charge["index_courant"] == index_courant
    assert etat_charge["backlog"] == backlog_fonctionnalites