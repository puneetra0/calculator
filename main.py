from tkinter import *

root = Tk()
root.title("Python GUI Calculator")
root.geometry("320x450")
root.resizable(False, False)

expression = ""
equation = StringVar()

def press(value):
    global expression
    expression += str(value)
    equation.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("")

entry = Entry(
    root,
    textvariable=equation,
    font=("Arial", 22),
    bd=10,
    relief=RIDGE,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15)

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        Button(
            root,
            text=text,
            width=6,
            height=2,
            font=("Arial", 16),
            command=equal
        ).grid(row=row, column=col)
    else:
        Button(
            root,
            text=text,
            width=6,
            height=2,
            font=("Arial", 16),
            command=lambda t=text: press(t)
        ).grid(row=row, column=col)

Button(
    root,
    text="C",
    width=28,
    height=2,
    font=("Arial", 16),
    command=clear
).grid(row=5, column=0, columnspan=4)

root.mainloop()
