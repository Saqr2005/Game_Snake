from turtle import Turtle
sam=Turtle
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score=0
        self.color("white")
        self.penup()
        self.goto(0,310)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score:{self.score}",align="center",font=("normal",25,"bold"))
    def incease_Scoreboard(self):
        self.score+=1
        self.clear()
        self.update_scoreboard()

    def game_over(self):
        self.goto(0,0)
        self.color("red")
        self.write("Game Over",align="center",font=("normal",40,"bold"))
        self.goto(0,-30)
        self.write(f"Score:{self.score}",align="center",font=("normal",30,"bold"))