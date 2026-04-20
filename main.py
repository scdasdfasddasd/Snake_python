from snake import Snake
from turtle import Turtle,Screen
from food import Food
from scoreboard import Scoreboard
import time
window=Screen()
window.setup(width=800,height=600)
window.bgcolor('black')
window.title('Snake Game')
window.tracer(0)
sam=Snake()
food=Food()
score=Scoreboard()
game_on=True
while game_on:
    sam.move()
    time.sleep(0.1)
    window.update()
    window.listen()
    window.onkey(sam.up,'Up')
    window.onkey(sam.left,'Left')
    window.onkey(sam.down,'Down')
    window.onkey(sam.right,'Right')
    if sam.head.distance(food)<15:
        sam.extend()
        food.appear()
        score.icrease_score()
    if sam.head.xcor() >370 or sam.head.xcor() <-370 or sam.head.ycor() >290 or sam.head.ycor() <-290:
        score.game_over()     
        game_on=False

    for segment in sam.turtles[0:-1]:
        if sam.head.distance(segment) <10:
            game_on=False
            score.game_over()   


window.exitonclick()




