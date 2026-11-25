# Ainazik Abdunabieva
# November 25, 2026
# Problem 5: Draw five squares using turtle
import turtle

def drawSquare(t, sz):
    """Get turtle t to draw a square of sz side"""
    for i in range(4):
        t.forward(sz)
        t.left(90)

wn = turtle.Screen()

alex = turtle.Turtle()
alex.color("blue")

size = 100                       # side of the outermost square
for i in range(5):               # draw 5 nested squares
    drawSquare(alex, size)
    # Move the turtle 10 units right and 10 units up (without drawing)
    # so the next, smaller square is centered inside the current one
    alex.penup()
    alex.forward(10)
    alex.left(90)
    alex.forward(10)
    alex.right(90)
    alex.pendown()
    size = size - 20             # each inner square is 20 smaller

wn.exitonclick()
