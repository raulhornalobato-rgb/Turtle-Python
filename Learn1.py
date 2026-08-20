import turtle as t

t.bgcolor("Black")
t.color("Blue")
t.speed(0)
t.hideturtle()

for i in range(25):
    t.forward(-90)
    t.right(90)
    t.left(120)
    t.forward(75)
t.mainloop()