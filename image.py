import tkinter as tk

window = tk.Tk()
window.title("Example")
window.geometry("800x600")

# Create a label that will show images
image_label = tk.Label(window)
image_label.pack(pady=20)

def display_image(widget, filename):
    widget.image = tk.PhotoImage(file=filename)   # keep reference alive
    widget.config(image=widget.image)

# Example button that loads an image
btn = tk.Button(
    window,
    text="Show Image",
    command=lambda: display_image(image_label, "RUSHE.png")
)
btn.pack()

window.mainloop()