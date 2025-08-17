import tkinter as tk

root = tk.Tk()

root.title("Calculator")

root.geometry("500x600")

root.resizable(0, 0)

def btn_equal():
    global expression
    result = str(eval(expression))
    input_text.set(result)
    expression = ""

def btn_clear():
    global expression
    expression = ""
    input_text.set("")

def btn_click(item):
    global expression
    expression = expression + str(item)
    input_text.set(expression)

expression = " "
input_text = tk.StringVar()

input_field = tk.Entry(root, font=("Arial", 24), width=22, textvariable = input_text)
input_field.pack(pady=20, padx=20)

input_field.pack(ipady=25)

frame = tk.Frame(root, width = 500, height = 400)
frame.pack()

#1

calc= tk.Button(frame, text="C", font=("Arial", 18), width=5, height=2, command=lambda: btn_clear())
calc.grid(row=1, column=0, padx=5, pady=5)

div= tk.Button(frame, text="/", font=("Arial", 18), width=5, height=2, command=lambda: btn_click('/'))
div.grid(row=1, column=1, padx=5, pady=5)

mul= tk.Button(frame, text="*", font=("Arial", 18), width=5, height=2, command=lambda: btn_click('*'))
mul.grid(row=1, column=2, padx=5, pady=5)

min= tk.Button(frame, text="-", font=("Arial", 18), width=5, height=2, command=lambda: btn_click('-'))
min.grid(row=1, column=3, padx=5, pady=5)

#2

plus= tk.Button(frame, text="+", font=("Arial", 18), width=5, height=5, command=lambda: btn_click('+'))
plus.grid(row=2, rowspan=2, column=3, padx=5, pady=5)

nine= tk.Button(frame, text="9", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(9))
nine.grid(row=2, column=2, padx=5, pady=5)

eight= tk.Button(frame, text="8", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(8))
eight.grid(row=2, column=1, padx=5, pady=5)

seven= tk.Button(frame, text="7", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(7))
seven.grid(row=2, column=0, padx=5, pady=5)

#3

six= tk.Button(frame, text="6", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(6))
six.grid(row=3, column=2, padx=5, pady=5)

five= tk.Button(frame, text="5", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(5))
five.grid(row=3, column=1, padx=5, pady=5)

four= tk.Button(frame, text="4", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(4))
four.grid(row=3, column=0, padx=5, pady=5)

#4

equal= tk.Button(frame, text="=", font=("Arial", 18), width=5, height=5, command=lambda: btn_equal())
equal.grid(row=4, column=3, rowspan=2, padx=5, pady=5)

three= tk.Button(frame, text="3", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(3))
three.grid(row=4, column=2, padx=5, pady=5)

two= tk.Button(frame, text="2", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(2))
two.grid(row=4, column=1, padx=5, pady=5)

one= tk.Button(frame, text="1", font=("Arial", 18), width=5, height=2, command=lambda: btn_click(1))
one.grid(row=4, column=0, padx=5, pady=5)

#5


zero= tk.Button(frame, text="0", font=("Arial", 18), width=12, height=2, command=lambda: btn_click(0))
zero.grid(row=5, column=0, columnspan=2, padx=5, pady=5)

dot= tk.Button(frame, text=".", font=("Arial", 18), width=5, height=2, command=lambda: btn_click('.'))
dot.grid(row=5, column=2, padx=5, pady=5)












root.mainloop()