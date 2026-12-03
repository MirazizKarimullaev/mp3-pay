import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

button_row = tk.Frame(window)
button_row.pack(pady=10)

tk.Button(button_row, text="OK").pack(side="left", padx=5)
tk.Button(button_row, text="Cancel").pack(side="left", padx=5)


window.mainloop()





