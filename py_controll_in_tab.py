import msvcrt
from random import *
import os
from colorama import init, ansi
init()

def reset_tab(tab, tab2):
    for i in range (12):
        for j in range (13):
            tab[i][0] = "0"
            tab[i][12] = "0"
            tab[11][j] = "0"
            tab2[i][0] = "0"
            tab2[i][12] = "0"
            tab2[11][j] = "0"
    return tab, tab2

def clear_and_print(tab2):
    print(ansi.clear_screen(), end="", flush=True)
    for row in tab2:
        print("|" + "|".join(f" {cell if cell is not None else ' '} " for cell in row) + "|")
    print("")
    print("")
    return tab2

tab = [[" " for j in range (13)] for i in range (12)]
tab2 = [[" " for j in range (13)] for i in range (12)]

print("Left : a")
print("Right : z")
print("")
print("")

tab[9][5] = "@"
tab, tab2 = reset_tab(tab, tab2)
tab = clear_and_print(tab2)
j = 5

while True:

    direction = msvcrt.getwch()
    if direction == "a":
        if tab2[9][j-1] == " ":
            tab2[9][j-1] = "@"
            j -= 1
            tab[9][j+1] = " "
            tab[9][j] = tab2[9][j]
    if direction == "z":
        if tab2[9][j+1] == " ":
            tab2[9][j+1] = "@"
            j += 1
            tab[9][j-1] = " "
            tab[9][j] = tab2[9][j]

    tab = clear_and_print(tab2)
    
    # obj1 = randint(1,12)
    # obj1 -> obj8
    # score = 0
    #
    # obj is a "V" wich goes down untill it hits the bottom arraw (12) or the player (@)
    # everytime it touches the bottom array (12) it goes back up in a new random spot
    # each obj has to be on a diferent column
    # with each time obj touches the bottom array (12), add 10 to score
    #
    # -add an internal clock-
    # 10 ticks in one second
    # lvl1 : obj moves every 10 ticks
    # lvl2 : obj moves every 7 ticks
    # lvl3 : obj moves every 5 ticks
    # lvl4 : obj moves every 3 ticks
    # lvl5 : obj moves every 1 tick
    #
    # -add an obj every 100 ticks-
    #
    # 
    # if direction == "a" or direction == "z":
    #     tab2[0][obj] = "V"
    #     for i in range(12):
    #         for j in range(13):
    #             if tab2[i+1][obj] == " ":
    #                 tab2[i+1][obj] = "V"
    #                 i += 1
    #                 tab[i-1][obj] = " "
    #                 tab[i][obj] = tab2[i][obj]
    #             if tab2[i+1][obj] == "@":
    #                 ## clear tab ##
    #                 print("YOU LOOSE")