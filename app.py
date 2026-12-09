import tkinter as tk
import pygame as pg
import os
import time
import random
pg.mixer.init()
pg.display.init()

def play(filename):
    import pygame
    pg.mixer.music.load(filename)
    pg.mixer.music.play()
    while pg.mixer.music.get_busy() == True:
        pg.time.Clock().tick(10)
play("WNKOLV_-_Rush_E_piano_original_(mp3.pm).mp3")