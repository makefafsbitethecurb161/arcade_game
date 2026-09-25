import msvcrt
import time
from random import *
import os
from colorama import init, ansi
init()

# Création des bords du plateau : murs gauche, droit et sol
# Le tableau fait 12 lignes x 13 colonnes
# Les cases "0" représentent les obstacles/bords du terrain
def reset_tab(tab):
    for i in range (12):
        for j in range (13):
            tab[i][0] = "0"
            tab[i][12] = "0"
            tab[11][j] = "0"
    return tab

# Efface l'écran et affiche le plateau dans la console
# Chaque cellule est mise entre barres pour donner un visuel de grille
def clear_and_print(tab):
    print(ansi.clear_screen(), end="", flush=True)
    for row in tab:
        print("|" + "|".join(f" {cell if cell is not None else ' '} " for cell in row) + "|")
    print("")
    print("")
    return tab

# Plateau de jeu vide
# tab[y][x] ; " " = case vide, "@" = joueur, "V" = objet tombant
# "0" = mur/sol

tab = [[" " for j in range (13)] for i in range (12)]

temps = time.time()  # permet a une actualisation plus rapide tu tableau, empeche le clignotement de l'affichage trop frequent
j = 5  # colonne initiale du joueur
# Position du joueur au centre du terrain
# 9 correspond à la ligne du joueur

tab[9][j] = "@"
tab = reset_tab(tab)
direction = " "  # touche actuelle lue au clavier
hauteur = 0  # ligne actuelle de l'objet tombant
obj1 = randint(1,11)  # colonne aléatoire de l'objet au départ
# On place le premier objet en haut du plateau

tab[hauteur][obj1] = "V"
frames = 0.1  # fréquence de rafraîchissement du jeu
vitesse = 10  # nombre de ticks avant que l'objet avance
cpt_vitesse = 0  # compteur interne pour gérer la vitesse
score = 0  # score du joueur

# Temps du dernier rafraîchissement, utilisé pour limiter les updates
derniere_maj = time.perf_counter()

# Boucle principale du jeu
# On continue tant qu'il n'y a pas de collision
while True:

    # Vérifie si une touche a été pressée
    # 'a' = gauche, 'z' = droite
    if msvcrt.kbhit():
        direction = msvcrt.getwch()

    # Met à jour la logique à intervalle régulier
    if time.perf_counter() - derniere_maj >= frames:
        derniere_maj = time.perf_counter()

        # Déplacement du joueur
        # On ne bouge que si la case cible est vide
        if direction == "a":
            if tab[9][j-1] == " ":
                tab[9][j-1] = "@"
                tab[9][j] = " "
                j -= 1
        if direction == "z":
            if tab[9][j+1] == " ":
                tab[9][j+1] = "@"
                tab[9][j] = " "
                j += 1

        # Gestion de la descente de l'objet
        # Le compteur augmente, puis quand il atteint la vitesse, l'objet descend
        cpt_vitesse += 1
        if cpt_vitesse == vitesse :
            cpt_vitesse = 0
            if tab[hauteur+1][obj1] == " ":
                tab[hauteur+1][obj1] = "V"
                tab[hauteur][obj1] = " "
                hauteur += 1
            if tab[hauteur+1][obj1] == "0":
                tab[hauteur][obj1] = " "
                obj1 = randint(1,11)
                hauteur = 0
                score += 1

        # Accélération du jeu tous les 3 points
        # Plus le score monte, plus l'objet tombe vite
        if score == 3:
           score = 0
           if vitesse > 1:
               vitesse -= 3

        # Affichage du plateau après chaque mise à jour
        tab = clear_and_print(tab)

        # Fin de partie si le joueur touche un objet ou si l'objet tombe dessus
        if direction == "z" and tab[9][j+1] == "V" or direction == "a" and tab[9][j-1] == "V" or tab[hauteur+1][obj1] == "@":
            break

# Message de fin lorsqu'on perd
print("you loose")

    # obj1 = randint(1,12)
    # obj1 -> obj8
    # level = 1...8
    # one obj per level
    #
    # obj is a "V" wich goes down untill it hits the bottom arraw (12) or the player (@)
    # everytime it touches the bottom array (12) it goes back up in a new random spot
    # each obj has to be on a diferent column
    # with each time obj touches the bottom array (12), add 1 to score
    #
    # every 3 score, the speed of the obj going down increases
    # it goes from 1 to 0.7 to 0.4 to 0.1 seconds before each moove
    #
    # level goes up by increments of 1 when at the fastest speed the object hits the bottom 5 times