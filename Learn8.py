import turtle as tu


tu.bgcolor("Black")
tu.color("Red")
tu.speed(1)

def func1():
    tu.begin_fill()
    tu.right(45)
    tu.forward(250)
    tu.left(90)
    tu.forward(250)

    tu.penup()
    tu.right(45)
    tu.forward(-90)
    tu.pendown()

    tu.circle(180)
    tu.penup()
    tu.forward(-180)
    tu.pendown()

    tu.circle(180)
    tu.end_fill()

func1()
tu.mainloop()