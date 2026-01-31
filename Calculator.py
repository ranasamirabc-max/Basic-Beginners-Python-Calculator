import tkinter as tk
root = tk.Tk()

root.title("Calculator")


e = tk.Entry(root, width= 60, borderwidth=5 )
e.grid(row = 0,columnspan=4, padx=10, pady=10 )




#Creating button
button_aC = tk.Button(root, text="AC", padx = 50, pady = 35, font=18,bg = "grey" , fg = "orange", command= button_aC )
button_delete = tk.Button( root, text= "⌫", bg = "grey", font=18, padx = 30, pady = 35, fg = "orange", command= button_delete)
button_divide = tk.Button(root, text = "/",bg = "grey", font=25, padx = 30, pady = 35, fg = "orange", command = button_divide)

button_7 = tk.Button(root, text="7", padx = 40, pady = 40, font=18, command= lambda: button_click(7))
button_8 = tk.Button(root, text="8", padx = 40, pady = 40, font=18, command= lambda: button_click(8) )
button_9 = tk.Button(root, text="9", padx = 40, pady = 40, font=18, command= lambda: button_click(9) )
button_multiply = tk.Button(root, text = "x",bg = "grey", font=18, padx = 40, pady = 40 , fg = "orange", command= button_multiply)

button_4 = tk.Button(root, text="4", padx = 40, pady = 40, font=18, command= lambda: button_click(4) )
button_5 = tk.Button(root, text="5", padx = 40, pady = 40, font=18, command= lambda: button_click(5) )
button_6 = tk.Button(root, text="6", padx = 40, pady = 40, font=18, command= lambda: button_click(6))
button_subtract = tk.Button(root, text = "-",bg = "grey", font=100, padx = 40, pady = 40, fg = "orange", command= button_subtract)

button_1 = tk.Button(root, text="1", padx = 40, pady = 40, font=18, command= lambda: button_click(1) )
button_2 = tk.Button(root, text="2", padx = 40, pady = 40, font=18, command= lambda: button_click(2) )
button_3 = tk.Button(root, text="3", padx = 40, pady = 40, font=18, command= lambda: button_click(3))
button_add = tk.Button (root, text = "+",bg = "grey", font=18, padx = 40, pady = 40, fg = "orange", command= button_add)

button_0 = tk.Button(root, text="0", padx = 40, pady = 40, font=18, command= lambda: button_click(0) )
button_equal = tk.Button(root,text="=", padx = 40, pady = 40, font=18, bg= "orange", fg= "white", command= button_equal)

#Displaying in the screen
PADX = 4
PADY = 4
button_aC.grid(row=1, column=0, columnspan=2, padx=PADX, pady=PADY, sticky="nsew")
button_delete.grid(row=1, column=2, padx=PADX, pady=PADY, sticky="nsew")
button_divide.grid(row=1, column=3, padx=PADX, pady=PADY, sticky="nsew")

button_7.grid(row=2, column=0, padx=PADX, pady=PADY, sticky="nsew")
button_8.grid(row=2, column=1, padx=PADX, pady=PADY, sticky="nsew")
button_9.grid(row=2, column=2, padx=PADX, pady=PADY, sticky="nsew")
button_multiply.grid(row=2, column=3, padx=PADX, pady=PADY, sticky="nsew")

button_4.grid(row=3, column=0, padx=PADX, pady=PADY, sticky="nsew")
button_5.grid(row=3, column=1, padx=PADX, pady=PADY, sticky="nsew")
button_6.grid(row=3, column=2, padx=PADX, pady=PADY, sticky="nsew")
button_subtract.grid(row=3, column=3, padx=PADX, pady=PADY, sticky="nsew")

button_1.grid(row=4, column=0, padx=PADX, pady=PADY, sticky="nsew")
button_2.grid(row=4, column=1, padx=PADX, pady=PADY, sticky="nsew")
button_3.grid(row=4, column=2, padx=PADX, pady=PADY, sticky="nsew")
button_add.grid(row=4, column=3, padx=PADX, pady=PADY, sticky="nsew")

button_0.grid(row=5, column=0, columnspan=2, padx=PADX, pady=PADY, sticky="nsew")
button_equal.grid(row=5, column=2, columnspan=2, padx=PADX, pady=PADY, sticky="nsew")

def button_click(number):
    current = e.get()
    e.delete(0,tk.END)
    e.insert(0, str(current) + str(number))


def button_aC():
    e.delete(0, tk.END)

def button_delete():
    current = e.get()
    if len(current) > 0:
        e.delete(len(current) - 1, tk.END)

def button_add():
    first_number = e.get()
    global f_num
    global operator
    operator = "addition"
    f_num = int(first_number)
    e.delete(0, tk.END)

def button_subtract():
    first_number = e.get()
    global f_num
    global operator
    operator = "subtraction"
    f_num = int(first_number)
    e.delete(0, tk.END)

def button_multiply():
    first_number = e.get()
    global f_num
    global operator
    operator = "multiplication"
    f_num = int(first_number)
    e.delete(0, tk.END)

def button_divide():
    first_number = e.get()
    global f_num
    global operator
    operator = "divide"
    f_num = int(first_number)
    e.delete(0, tk.END)
   
def button_equal():
    second_number = e.get()
    e.delete(0, tk.END)

    if operator == "addition":
        e.insert(0, f_num + int(second_number))

    if operator == "subtraction":
        e.insert (0, f_num - int(second_number))

    if operator == "multiplication":
        e.insert (0, f_num * int(second_number))
    
    if operator == "divide":
        e.insert (0, f_num / int(second_number))

root.mainloop()