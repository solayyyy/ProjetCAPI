from src.rules import evaluer_votes


def test_CA_04_1_strict_tour_1_unanimite():
    # Vérifie que la règle stricte valide dès le tour 1 si tout le monde vote pareil
    # Arrange
    votes = ["5", "5", "5"]
    regle = "strict"
    tour = 1

    # Act
    resultat = evaluer_votes(votes, regle, tour)

    # Assert
    assert resultat.statut == "valide"
    assert resultat.valeur_retenue == "5"

def test_CA_04_2_strict_tour_1_divergence():
    # Vérifie que la règle stricte ne valide pas si les votes sont différents
    # Arrange
    votes = ["5", "5", "8"]
    regle = "strict"
    tour = 1

    # Act
    resultat = evaluer_votes(votes, regle, tour)

    # Assert
    assert resultat.statut == "revote"
    assert resultat.valeur_retenue is None

def test_CA_05_1_Majorité_tour_1_divergence_unanimite():
    # Vérifie que la règle majoritaire ne valide pas si les votes sont différents
    # Arrange
    votes = ["5", "5", "8"]
    regle = "majorité"
    tour = 1

    # Act
    resultat = evaluer_votes(votes, regle, tour)

    # Assert
    assert resultat.statut == "revote"
    assert resultat.valeur_retenue is None

def test_CA_05_2_Majorité_tour_2_valide():
    # Vérifie que la règle majoritaire valide si les votes sont majoritaires au tour 2
    # Arrange
    votes = ["5", "5", "8"]
    regle = "majorité"
    tour = 2

    # Act
    resultat = evaluer_votes(votes, regle, tour)

    # Assert
    assert resultat.statut == "validé"
    assert resultat.valeur_retenue == "5"

def test_CA_05_3_Majorité_tour_2_egalité():
    # Vérifie que la règle majoritaire ne valide pas si les votes sont egaux
    # Arrange
    votes = ["5", "5", "8", "8"]
    regle = "majorité"
    tour = 2

    # Act
    resultat = evaluer_votes(votes, regle, tour)

    # Assert
    assert resultat.statut == "revote"
    assert resultat.valeur_retenue is None

def test_CA_05_3_Majorité_tour_2_valide():
    # Vérifie que la règle majoritaire valide si les votes sont unanimes
    # Arrange
    votes = ["8", "8", "8"]
    regle = "majorité"
    tour = 2

    # Act
    resultat = evaluer_votes(votes, regle, tour)

    # Assert
    assert resultat.statut == "validé"
    assert resultat.valeur_retenue == "8"