import tkinter as tk

root = tk.Tk()
root.title("Show Image and Move Button")

img = tk.PhotoImage(file="RUSHE.png")

image_label = tk.Label(root)

def show_image():
    # Show the image
    image_label.config(image=img)
    image_label.pack(side="top", pady=10)

    # Move the button to the bottom
    button.pack_forget()
    button.pack(side="bottom", pady=10)

button = tk.Button(root, text="Show Image", command=show_image)
button.pack(side="top", pady=10)

root.mainloop()