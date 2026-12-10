import tkinter as tk
import pygame as pg
import os
import time
import random
pg.mixer.init()
pg.display.init()

def play(filename):
    pg.mixer.music.load(filename)
    pg.mixer.music.play()
    while pg.mixer.music.get_busy() == True:
        continue
#play("RE.mp3")
#play("MEGALOVANIA.mp3")
#play("Rain.mp3")
#play("taste.mp3")
x = input("what song?")
