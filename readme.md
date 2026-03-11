# Hello Python – Tkinter Example

This is a simple **Hello World GUI application** written in Python using **Tkinter**, the standard GUI library included with Python.

The application creates a window with a button. When the button is clicked, the text **"Hello Python!"** appears in the output area.

---

## Requirements

* Python **3.x**
* Tkinter (usually included with Python)

Test if Tkinter is installed:

```
python3 -m tkinter
```

If a small window opens, Tkinter is working.

### macOS (Homebrew users)

If Tkinter is missing:

```
brew install python-tk
```

---

## Example Code

```python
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
```

---

## How to Run

Save the file as:

```
app.py
```

Run the program:

```
python3 app.py
```

---

## What This Example Shows

* Creating a **window** with Tkinter
* Adding a **button**
* Creating a **text output area**
* Running code when a **button is clicked**
* Updating text in the GUI

---

## How It Works

1. `tk.Tk()` creates the main application window.
2. `Text()` creates a text box for output.
3. `Button()` creates a clickable button.
4. `command=button_clicked` connects the button to a function.
5. `window.mainloop()` starts the GUI event loop.

---

## Expected Result

When the program runs, a window appears with a **Hello** button.
Each time the button is clicked, the text **"Hello Python!"** is added to the output box.

---

## Project Structure

```
hello-python/
│
├─ app.py
└─ README.md
```

---

## License

This example is provided for learning purposes.
