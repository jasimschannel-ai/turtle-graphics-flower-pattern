import turtle
turtle.speed(0)
turtle.bgcolor("black")
turtle.pencolor("blue")
turtle.fillcolor("magenta")
turtle.begin_fill()
for i in range(40):
    for j in range(4):
        turtle.forward(80)
        turtle.right(90)
    turtle.right(10)
turtle.end_fill()
turtle.done()