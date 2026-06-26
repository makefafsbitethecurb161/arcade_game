import msvcrt
import time
from random import *
import os
from colorama import init, ansi
init()

def reset_tab(tab):
    for i in range (12):
        for j in range (13):
            tab[i][0] = "0"
            tab[i][12] = "0"
            tab[11][j] = "0"
    return tab

def clear_and_print(tab):
    print(ansi.clear_screen(), end="", flush=True)
    for row in tab:
        print("|" + "|".join(f" {cell if cell is not None else ' '} " for cell in row) + "|")
    print("")
    print("")
    return tab

tab = [[" " for j in range (13)] for i in range (12)]

temps = time.time()
j = 5
tab[9][j] = "@"
tab = reset_tab(tab)
direction = " "
hauteur = 0
obj1 = randint(1,11)
tab[hauteur][obj1] = "V"
frames = 0.1
vitesse = 10
cpt_vitesse = 0
score = 0
derniere_maj = time.perf_counter()

while True:

    if msvcrt.kbhit():
        direction = msvcrt.getwch()

    if time.perf_counter() - derniere_maj >= frames:
        derniere_maj = time.perf_counter()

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

        if score == 3:
           score = 0
           if vitesse > 1:
               vitesse -= 3

        tab = clear_and_print(tab)  
        if direction == "z" and tab[9][j+1] == "V" or direction == "a" and tab[9][j-1] == "V" or tab[hauteur+1][obj1] == "@":
            break
        
print("you loose")
    
    # obj1 = randint(1,12)
    # obj1 -> obj8
    # score = 0*
    # level = 1...5
    #
    # obj is a "V" wich goes down untill it hits the bottom arraw (12) or the player (@)
    # everytime it touches the bottom array (12) it goes back up in a new random spot
    # each obj has to be on a diferent column
    # with each time obj touches the bottom array (12), add 1 to score
    #
    # -add an internal clock-
    # 10 ticks in one second
    # lvl1 : obj moves every 10 ticks
    # lvl2 : obj moves every 7 ticks
    # lvl3 : obj moves every 4 ticks
    # lvl4 : obj moves every 1 ticks
