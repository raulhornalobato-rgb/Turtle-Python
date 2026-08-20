import turtle as tu

tu.bgcolor("Black")
tu.color("Cyan")
tu.speed(0.5)

for pi in range(125):
    tu.forward(pi-120)
    tu.left(120)
    tu.forward(120)
    tu.left(120)
    tu.forward(120)
tu.mainloop()