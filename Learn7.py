import turtle as tu

tu.bgcolor("Black")
tu.color("White")
tu.speed(0)

for Var in range(1000):
    tu.circle(Var-100)
    tu.right(Var-90)
    tu.forward(200)
    tu.left(90)

tu.mainloop()