import tkinter as tk

# -------------------------
# Calculator Functions
# -------------------------

def add_to_expression(value):
    #Button press hone par value expression me add kare
    global expression
    expression += str(value)
    display_text.set(expression)


def calculate_result():
    #Expression ko evaluate kare
    global expression
    try:
        result = eval(expression)
        display_text.set(result)
        expression = str(result)
    except:
        display_text.set("Error")
        expression = ""


def clear_screen():
    #Display clear kare
    global expression
    expression = ""
    display_text.set("")


# Main Window Setup

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

expression = ""
display_text = tk.StringVar()


# Display Screen

display = tk.Entry(
    root,
    textvariable=display_text,
    font=("Arial", 18),
    bd=10,
    relief="sunken",
    justify="right"
)
display.pack(fill="both", padx=10, pady=10)

# Buttons Section


button_frame = tk.Frame(root)
button_frame.pack()

button_data = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

for text, row, col in button_data:
    if text == "=":
        tk.Button(
            button_frame,
            text=text,
            width=5,
            height=2,
            command=calculate_result
        ).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(
            button_frame,
            text=text,
            width=5,
            height=2,
            command=lambda value=text: add_to_expression(value)
        ).grid(row=row, column=col, padx=5, pady=5)


# Clear Button

tk.Button(
    root,
    text="Clear",
    width=22,
    height=2,
    command=clear_screen
).pack(pady=10)

root.mainloop()
