from turtle import Turtle
import random
class Foos(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("red")
        self.penup()
        self.shapesize(.5,.5)
        self.appear()
    def appear(self):
        random_x=random.randrange(-435,435)
        random_y=random.randrange(-335,300)
        self.goto(random_x,random_y)
        



