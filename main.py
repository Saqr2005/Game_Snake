#Game Snake
#2-window.tracer(): is function using to track code executiono step-by-step runtime 
#3-window.update() : is function redraw and refresh the Screen to show the new changes 
#4-window.listen() :Run تسمع اي ضغطه في الكيبورد  مندون هذا الفنكشن لا تقدر استعمال الكيبورد عندما تسوي البرنامج حقك 
#5-window.onkey(reaction,action)  : هنا رده الفعل عندما تضغط اي مفتاح في الكيبورد   action تحط اي مفتاح في الكيبورد هنا 
#snake.head.distance(snake.turtles[i])<1 لو انصدم في الجسمه 
from turtle import Turtle,Screen
from snake import Snake
from food import Foos
from scorboard import Scoreboard
import time

window=Screen()
window.setup(width=900,height=700)
window.bgcolor("black")
window.tracer(0)

snake=Snake()
food=Foos()
score=Scoreboard()
Game_on=True
while Game_on:
    snake.move_snake()
    window.update()
    time.sleep(0.2)
    window.listen()
    #الاسهم 
    window.onkey(snake.UP,"Up")
    window.onkey(snake.LEFT,"Left")
    window.onkey(snake.RIGHT,"Right")
    window.onkey(snake.DOWN,"Down")
    if snake.head.distance(food)<25:# if distance between head for snake and body for food small than 15 
        food.appear()
        snake.extend()
        score.incease_Scoreboard()
    for i in range(len(snake.turtles)-1):
        if snake.head.distance(snake.turtles[i])<1 or snake.head.xcor()>440 or snake.head.xcor()<-440 or snake.head.ycor()>340 or snake.head.ycor()<-340:
            Game_on=False
            score.game_over()






        


    
   

   





window.exitonclick()
