import math
import tkinter as tk

first_number = None
operator = None
start_new = True


def show(text):
    global start_new
    display.delete(0, tk.END)
    display.insert(0, text)
    start_new = True


def clean(value):
    if value == int(value):
        return int(value)
    return value


def press_number(n):
    global start_new
    if start_new:
        display.delete(0, tk.END)
        start_new = False
    display.insert(tk.END, n)


def press_operator(op):
    global first_number, operator, start_new
    try:
        first_number = float(display.get())
    except ValueError:
        show("Error")
        return
    operator = op
    start_new = True


def press_equals():
    global operator
    if operator is None:
        return
    try:
        second = float(display.get())
    except ValueError:
        show("Error")
        return

    if operator == "+":
        result = first_number + second
    elif operator == "-":
        result = first_number - second
    elif operator == "*":
        result = first_number * second
    else:
        if second == 0:
            show("Cannot divide by 0")
            operator = None
            return
        result = first_number / second

    show(clean(result))
    operator = None


def press_clear():
    global first_number, operator
    first_number = None
    operator = None
    show("0")


def press_sqrt():
    try:
        value = float(display.get())
    except ValueError:
        show("Error")
        return
    if value < 0:
        show("Error")
        return
    show(clean(math.sqrt(value)))


def press_percent():
    try:
        value = float(display.get())
    except ValueError:
        show("Error")
        return
    show(clean(value / 100))


def press_negate():
    try:
        value = float(display.get())
    except ValueError:
        show("Error")
        return
    show(clean(-value))


def press_backspace():
    text = display.get()[:-1]
    if text == "" or text == "-":
        text = "0"
    display.delete(0, tk.END)
    display.insert(0, text)


window = tk.Tk()
window.title("My Calculator")

display = tk.Entry(window, font=("Arial", 20), justify="right")
display.grid(row=0, column=0, columnspan=4, padx=5, pady=5, sticky="we")
display.insert(0, "0")

extras = [
    ("√", press_sqrt),
    ("%", press_percent),
    ("±", press_negate),
    ("⌫", press_backspace),
]

for c, (label, action) in enumerate(extras):
    tk.Button(window, text=label, width=5, height=2,
              font=("Arial", 14), command=action).grid(
              row=1, column=c, padx=2, pady=2)

layout = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

for r, row in enumerate(layout, start=2):
    for c, text in enumerate(row):
        if text in "+-*/":
            cmd = lambda t=text: press_operator(t)
        elif text == "=":
            cmd = press_equals
        else:
            cmd = lambda t=text: press_number(t)
        tk.Button(window, text=text, width=5, height=2,
                  font=("Arial", 14), command=cmd).grid(
                  row=r, column=c, padx=2, pady=2)

tk.Button(window, text="Clear", font=("Arial", 14),
          command=press_clear).grid(
          row=6, column=0, columnspan=4, sticky="we", padx=2, pady=2)

window.mainloop()
