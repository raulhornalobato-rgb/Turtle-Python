import turtle as tu
import tkinter as tk
import random

tu.bgcolor("Black")
tu.color("Cyan")

root = tk.Tk()
root.geometry("300x300")
root.title("Control Panel")
root.resizable(False,False)

Button1 = tk.Button(root, width=6,height=3,bg="Red",text="↑",font=("Consolas",10),command=lambda:funcUpA())
Button1.place(x=120)

Button2 = tk.Button(root, width=6,height=3,bg="Red",text="↓",font=("Consolas",10),command=lambda:funcDownA())
Button2.place(x=120,y=60)

Button3 = tk.Button(root, width=6,height=3,bg="Red",text="←",font=("Consolas",10),command=lambda:funcLeftA())
Button3.place(x=60,y=60)

Button4 = tk.Button(root, width=6,height=3,bg="Red",text="→",font=("Consolas",10),command=lambda:funcRightA())
Button4.place(x=180,y=60)

Underline1 = tk.Canvas(root, width=2000,height=8,bg="Black")
Underline1.place(x=-250,y=140)

ConfigureButton1 = tk.Button(root,bg="Red",text="Change Background",command=lambda:funcChange1())
ConfigureButton1.place(y=150)

ConfigureButton2 = tk.Button(root,bg="Red",text="Change Paint Color",command=lambda:funcChange2())
ConfigureButton2.place(y=175)

BeginFill = tk.Button(root,bg="Red",text="Begin Fill",command=lambda:funcFill())
BeginFill.place(y=250)

EndFill = tk.Button(root,bg="Red",text="End Fill",command=lambda:funcEndFill())
EndFill.place(y=275)

def funcUpA():
    for i in range(15):
        tu.forward(2)
def funcDownA():
    for i in range(15):
        tu.forward(-2)
def funcLeftA():
    for i in range(15):
        tu.left(2)
def funcRightA():
    for i in range(15):
        tu.right(2)
def funcChange1():
    Var1 = random.randint(1,8)
    if Var1 == 1:
        tu.bgcolor("Black")
    if Var1 == 2:
        tu.bgcolor("White")
    if Var1 == 3:
        tu.bgcolor("Red")
    if Var1 == 4:
        tu.bgcolor("Navy")
    if Var1 == 5:
        tu.bgcolor("Green")
    if Var1 == 6:
        tu.bgcolor("Saddle Brown")
    if Var1 == 7:
        tu.bgcolor("Orange")
    if Var1 == 8:
        tu.bgcolor("GoldenRod1")
def funcChange2():
    Var2 = random.randint(1,8)
    if Var2 == 1:
        tu.color("Blue")
    if Var2 == 2:
        tu.color("Red")
    if Var2 == 3:
        tu.color("Green")
    if Var2 == 4:
        tu.color("Yellow")
    if Var2 == 5:
        tu.color("Orange")
    if Var2 == 6:
        tu.color("Purple")
    if Var2 == 7:
        tu.color("Orange")
    if Var2 == 8:
        tu.color("Cyan")
def funcFill():
    tu.begin_fill()
def funcEndFill():
    tu.end_fill()
tu.mainloop()
root.mainloop()