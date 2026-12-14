import tkinter as tk
import keyboard as kb
import pygame as pg
import os
import time
import random
pg.mixer.init()
pg.display.init()

def play(filename):
    pg.mixer.music.load(filename)
    pg.mixer.music.play()
    y = True
    while pg.mixer.music.get_busy() == True and y == True:
        try:
            if kb.is_pressed('q'):
                y = False
                print("music quit")
                while True:
                    if kb.is_pressed('q'):
                        continue
                    else:
                        break
            continue
        except:

            continue
        continue
#play("RE.mp3")
#play("MEGA.mp3")
#play("Rain.mp3")
#play("taste.mp3")

window = tk.Tk()
window.title("Sign Up")
window.configure(bg="#3AA35A")
window.geometry("1000x1000")

#    --- pack() is used for the window's own widgets ---

choose_1 = tk.Button(
    window, text="rush e",
    font=("Arial", 12, "bold"),
    bg="#2b6cb0", fg="white",
    activebackground="#1a4a80", activeforeground="white",
    cursor="hand2", padx=20, pady=4,
    command= play("RE.mp3")
)
choose_1.pack()


window.mainloop()
x=int(input("son"))
if x==1:
    play("RE.mp3")
elif x==2:
    play("MEGA.mp3")
elif x==3:
    play("Rain.mp3")
elif x==4:
    play("taste.mp3")