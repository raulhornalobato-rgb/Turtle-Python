import turtle as tu
tu.bgcolor("Black")
tu.color("Orange")
tu.speed(0)

for i in range(1000):
    tu.forward(i-50)
    tu.circle(25)
    tu.right(90)
    tu.right(50)
    tu.penup()
    tu.forward(150)
    tu.pendown()
    tu.right(25)
tu.mainloop()