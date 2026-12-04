import tkinter as tk
window = tk.Tk()
label = tk.Label(
    window,
    text="Welcome!",
    font=("Arial", 18, "bold"),
    fg="white",          # text color
    bg="#2b6cb0",        # background color
    padx=20, pady=10,    # space inside the label
    cursor="hand1",
    activebackground="orange"
)
window.resizable(False, False)

label.pack(pady=10)
window.mainloop()