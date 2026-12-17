import tkinter as tk
from tkinter import ttk

# Create and configure the window
win = tk.Tk()
win.title("Tkinter File Example")

#############
# Function to be executed when the append button is clicked
# Change this to whatever you want to happen when the button is clicked.
#############
def append_click():
    # Open a text file in append mode, and write the user's string to it
    with open('tkinter_reddit_example.txt', 'a') as f:
        f.write(usertext.get() + '\n')
        # Change the button's text to indicate the function ran
        append_button.configure(text='Appended!')

# Label for the textbox
textbox_label = ttk.Label(win, text="Text to append:")
textbox_label.grid(column=0, row=0)

# Textbox for the user to type in
usertext = tk.StringVar()
usertext_entered = ttk.Entry(win, textvariable=usertext)
usertext_entered.grid(column=0, row=1)

# Button for user to click to append text to a file
append_button = ttk.Button(win, text='Append', command=append_click)
append_button.grid(column=0, row=2)

# Place the cursor in the text box when the app is started
usertext_entered.focus()

win.mainloop()