import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)

    X = cars[VARIABLES]
    y = cars[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    test = cars.loc[X_test.index]
    return modele, test

def read_propositions(text):
    text = text.replace(",", ".")

    try:
        valeur = float(text)
    except ValueError:
        return None

    if valeur > 0:
        return valeur

    return None

def compare(proposition_player, proposition_ai, real_value):
    erreur_player = abs(proposition_player - real_value)
    erreur_ai = abs(proposition_ai - real_value)

    if erreur_player < erreur_ai:
        return "player"

    if erreur_ai < erreur_player:
        return "ai"

    return "draw"

def play_game(modele, test, nb_rounds=5):
    voitures = test.sample(nb_rounds)

    manche = 0
    score_player = 0
    score_ai = 0
    erreurs_player = []
    erreurs_ai = []

    for index, car in voitures.iterrows():
        manche = manche + 1

        print()
        print("Manche", manche, "sur", nb_rounds)
        print("Voiture :", car["name"])
        print("Année :", car["year"])
        print("Poids :", car["weight"], "kg")
        print("Puissance :", car["horsepower"], "ch")
        print("Cylindrée :", car["cylinders"], "cm³")

        proposition_player = None

        while proposition_player is None:
            texte = input("Votre estimation en L/100 km : ")
            proposition_player = read_propositions(texte)

            if proposition_player is None:
                print("Entrez un nombre supérieur à zéro, par exemple 8,5.")

        caracteristiques = voitures.loc[[index], VARIABLES]
        proposition_ai = modele.predict(caracteristiques)[0]
        real_value = car[TARGET]

        gagnant = compare(proposition_player, proposition_ai, real_value)

        erreur_player = abs(proposition_player - real_value)
        erreur_ai = abs(proposition_ai - real_value)
        erreurs_player.append(erreur_player)
        erreurs_ai.append(erreur_ai)

        print("Vraie consommation :", real_value, "L/100 km")
        print("Votre estimation :", proposition_player, "L/100 km")
        print("Estimation de l'IA :", round(proposition_ai, 2), "L/100 km")

        if gagnant == "player":
            score_player = score_player + 1
            print("Vous gagnez la manche !")
        elif gagnant == "ai":
            score_ai = score_ai + 1
            print("L'IA gagne la manche.")
        else:
            print("Égalité !")

        print("Score : vous", score_player, "-", score_ai, "IA")

    moyenne_player = sum(erreurs_player) / len(erreurs_player)
    moyenne_ai = sum(erreurs_ai) / len(erreurs_ai)

    print()
    print("Partie terminée !")
    print("Score final : vous", score_player, "-", score_ai, "IA")
    print("Votre erreur moyenne :", round(moyenne_player, 2), "L/100 km")
    print("Erreur moyenne de l'IA :", round(moyenne_ai, 2), "L/100 km")

if __name__ == "__main__":
    modele, test = train_ai("voitures.csv")
    play_game(modele, test)