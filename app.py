import tkinter as tk

window = tk.Tk()
window.title("Hello Python")
window.geometry("400x300")

# Text output area
output = tk.Text(window, height=10, width=40)
output.pack(pady=10)

def button_clicked():
    output.insert(tk.END, "Hello Python!\n")

button = tk.Button(window, text="Hello", command=button_clicked)
button.pack()

window.mainloop()