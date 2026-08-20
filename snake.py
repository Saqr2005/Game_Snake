#1-.setheading():  تقوم بتوجيه الشئ بناء الادتجاهات الاربعه  الثابتين 
from turtle import Turtle
import random
class Snake:
    def __init__(self):
        self.position=[(-40,0),(-20,0),(0,0)]
        self.turtles=[]
        self.create_snake()
        self.head=self.turtles[-1]
    def create_snake(self):
        for i in range(len(self.position)):
            new_turtle=Turtle("square")
            new_turtle.penup()
            new_turtle.color("white")
            new_turtle.goto(self.position[i])
            self.turtles.append(new_turtle)
    def extend(self):#هذا يقوم بتطويل الثعبان
            new_turtle=Turtle("square")
            new_turtle.penup()
            new_turtle.color("white")
            new_turtle.goto(self.turtles[0].pos())
            self.turtles.insert(0,new_turtle)
    def move_snake(self):
        for i in range(len(self.turtles)-1):
            self.turtles[i].goto(self.turtles[i+1].pos())#go to  next location  
        self.head.forward(20)#head

    def UP(self):
        self.head.setheading(90)
    def LEFT(self):
            self.head.setheading(180)
    def RIGHT(self):
            self.head.setheading(0)
    def DOWN(self):
           self.head.setheading(270)
        
