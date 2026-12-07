import tkinter
import pygame
import os
import time
import random

def play(filename):
    import pygame
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy() == True:
        pygame.time.Clock().tick(10)
play('WNKOLV_-_Rush_E_piano_original_(mp3.pm).mp3')