from tkinter import *
from math import sqrt
# ---------- Functions ----------
def click(value):
    current = display.get()
    try:
        if value == "=":
            result = str(eval(current))
            display.delete(0, END)
            display.insert(END, result)
        elif value == "C":
            display.delete(0, END)
        elif value == "⌫":
            display.delete(len(current)-1, END)
        elif value == "√":
            result = str(sqrt(float(current)))
            display.delete(0, END)
            display.insert(END, result)
        elif value == "x²":
            result = str(float(current) ** 2)
            display.delete(0, END)
            display.insert(END, result)
        elif value == "1/x":
            result = str(1 / float(current))
            display.delete(0, END)
            display.insert(END, result)
        elif value == "+/-":
            if current.startswith("-"):
                display.delete(0)
            else:
                display.insert(0, "-")
        else:
            display.insert(END, value)
    except:
        display.delete(0, END)
        display.insert(END, "Error")
# ---------- Window ----------
root = Tk()
root.title("Calculator")
root.geometry("520x700")
root.configure(bg="#1e1e1e")
root.state("zoomed")
# ---------- Display ----------
display = Entry(
    root,
    font=("Segoe UI", 32),
    bg="#1e1e1e",
    fg="white",
    bd=0,
    justify="right",
    insertbackground="white"
)
display.place(x=20, y=40, width=480, height=120)
# ---------- Buttons ----------
buttons = [
    ["%", "CE", "C", "⌫"],
    ["1/x", "x²", "√", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["+/-", "0", ".", "="]
]
# Colors
btn_bg = "#333333"
btn_fg = "white"
equal_bg = "#d291e4"
# ---------- Create Buttons ----------
x = 20
y = 180
w = 115
h = 90
gap = 5
for row in buttons:
    x = 20
    for btn in row:
        bg = equal_bg if btn == "=" else btn_bg
        Button(
            root,
            text=btn,
            font=("Segoe UI", 20),
            bg=bg,
            fg=btn_fg,
            bd=0,
            activebackground="#555555",
            activeforeground="white",
            command=lambda b=btn: click(b)
        ).place(x=x, y=y, width=w, height=h)
        x += w + gap
    y += h + gap
# ---------- Run ----------
root.mainloop()