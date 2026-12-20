from turtle import Turtle, Screen
import random

tim = Turtle()
colours = ["red", "blue", "green", "yellow", "orange", "purple", "pink", "brown", "black", "cyan"]

def draw_shape(sides):
    angle = 360 /sides
    for i in range(sides):
        tim.forward(100)
        tim.right(angle)

for shape in range(3,11):
    color = random.choice(colours)
    tim.color(color)
    draw_shape(shape)


screen = Screen()
screen.exitonclick()