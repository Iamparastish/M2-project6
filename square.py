import turtle

def draw_square():
    screen = turtle.Screen()
    screen.title("Python Turtle : Square")

    pen = turtle.Turtle()
    pen.shape("turtle")
    pen.color("blue")
    pen.speed(1)

    for _ in range(4):
        pen.forward(100)
        pen.right(90)

    screen.exitonclick()



draw_square()