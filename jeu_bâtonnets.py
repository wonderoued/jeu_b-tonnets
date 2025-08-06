import random
import pyttsx3

# Initialisation de la voix
voix = pyttsx3.init()
voix.setProperty('rate', 150)  # Vitesse de la voix

def parler(texte):
    """Fait parler le jeu."""
    print(texte)
    voix.say(texte)
    voix.runAndWait()

def afficher_batonnets(nombre):
    visuel = "🟫 " * nombre
    print(f"\nBâtonnets restants : {visuel}({nombre})")
    parler(f"Il reste {nombre} bâtonnets.")

def demander_retrait(nom, maximum):
    while True:
        try:
            parler(f"{nom}, combien de bâtonnets veux-tu retirer ? entre 1 et 3.")
            choix = int(input(f"{nom}, ton choix (1-3) : "))
            if choix < 1 or choix > 3:
                parler("Tu dois choisir entre 1 et 3 bâtonnets.")
            elif choix > maximum:
                parler(f"Il ne reste que {maximum} bâtonnets. Choisis un nombre plus petit.")
            else:
                return choix
        except ValueError:
            parler("Saisie invalide. Réessaie avec un nombre.")

def ia_random(max_batonnets):
    return random.randint(1, min(3, max_batonnets))

def ia_strategique(max_batonnets):
    choix = max_batonnets % 4
    return choix if choix != 0 else random.randint(1, min(3, max_batonnets))

def choisir_mode():
    parler("Choisis un mode de jeu.")
    print("1. Deux joueurs")
    print("2. Contre l'ordinateur aléatoire")
    print("3. Contre l'ordinateur stratégique")
    while True:
        try:
            parler("Tape 1, 2 ou 3.")
            choix = int(input("Ton choix : "))
            if choix in [1, 2, 3]:
                return choix
            else:
                parler("Choix invalide. Essaie encore.")
        except ValueError:
            parler("Erreur de saisie.")

def jeu():
    parler("Bienvenue dans le jeu des bâtonnets. Le but est de ne pas prendre le dernier bâtonnet.")
    batonnets = 21
    mode = choisir_mode()

    if mode == 1:
        joueur1 = input("Nom du joueur 1 : ")
        joueur2 = input("Nom du joueur 2 : ")
    else:
        joueur1 = input("Quel est ton prénom ? : ")
        joueur2 = "Ordinateur"

    joueurs = [joueur1, joueur2]
    tour = 0

    while batonnets > 0:
        afficher_batonnets(batonnets)
        joueur = joueurs[tour % 2]

        if joueur == "Ordinateur":
            if mode == 2:
                retrait = ia_random(batonnets)
            else:
                retrait = ia_strategique(batonnets)
            parler(f"L'ordinateur retire {retrait} bâtonnet(s).")
        else:
            retrait = demander_retrait(joueur, batonnets)

        batonnets -= retrait

        if batonnets == 0:
            afficher_batonnets(0)
            parler(f"{joueur} a pris le dernier bâtonnet. Il ou elle a perdu.")
            break

        tour += 1

if __name__ == "__main__":
    jeu()
