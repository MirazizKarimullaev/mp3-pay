import tkinter as tk
import keyboard as kb
import pygame as pg
import os
import time
import random
from tkinter import PhotoImage
from PIL import Image, ImageTk

pg.mixer.init()
pg.display.init()
song = {
    "1": {
        "name": "Rush E",
        "mp3id": "RE.mp3",
        "imageid": "RUSHE.png",
        "artist": "Sheet Music Boss",
        "length": "2:44"},
    "2" :  {
        "name": "MEGALOVANIA",
        "mp3id": "MEGA.mp3",
        "imageid": None,
        "artist": "Toby Fox",
        "length": "2:40"},
    "3" :  {
        "name": "Money Game part 1",
        "mp3id": "MoneyGame.mp3",
        "imageid": None,
        "artist": "Ren",
        "length": "3:28"},
    "4" :  {
        "name": "Money Game part 2 (Clean)",
        "mp3id": "mg2clean.mp3",
        "imageid": None,
        "artist": "Ren",
        "length": "3:38"},
    "5" :  {
        "name": "Money Game part 3 (Clean)",
        "mp3id": "mg3clean.mp3",
        "imageid": None,
        "artist": "Ren",
        "length": "9:19"},
}
def play(filename):
    pg.mixer.music.load(filename)
    pg.mixer.music.play(loops=0)
def KAKAPOOPOO(filename):
    if pg.mixer.music.get_busy() != True:
            play(filename)
#play("RE.mp3")
#play("MEGA.mp3")
#play("Rain.mp3")
#play("taste.mp3")


window = tk.Tk()
window.title("Play song")
window.configure(bg="#3AA35A")
window.geometry("1000x1000")

image = Image.open('RUSHE.png')
image = tk.PhotoImage(image)

image1 = tk.Label(window, image=image

#tk.Label ( parameters )
# parameters , screen (blablabla) text

# choose_1 = tk.Button(
#     window, text="Rush E",
#     font=("Arial", 12, "bold"),
#     bg="#2b6cb0", fg="white",
#     activebackground="#1a4a80", activeforeground="white",
#     cursor="hand2", padx=20, pady=4,
#     command=lambda: KAKAPOOPOO(song["1"]["mp3id"])
# )
# choose_2 = tk.Button(
#     window, text="MEGALOVAINA",
#     font=("Arial", 12, "bold"),
#     bg="#2b6cb0", fg="white",
#     activebackground="#1a4a80", activeforeground="white",
#     cursor="hand2", padx=20, pady=4,
#     command=lambda: KAKAPOOPOO(song["2"]["mp3id"])
# )
# choose_1.pack()
# choose_2.pack()
image1.pack()
window.mainloop()

