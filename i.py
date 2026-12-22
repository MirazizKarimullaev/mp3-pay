import tkinter as tk

root = tk.Tk()
root.title("Show Image on Click")

# Load the image once
img = tk.PhotoImage(file="RUSHE.png")

# Placeholder for the label (starts empty)
image_label = tk.Label(root)

def show_image():
    image_label.config(image=img)
    image_label.pack(side="top", pady=10)

# Button stays at the bottom
button = tk.Button(root, text="Show Image", command=show_image)
button.pack(side="bottom", pady=10)

root.mainloop()
