from turtle import Turtle,Screen
import random
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.color('red')
        self.shape('circle')
        self.penup()
        self.shapesize(0.5,0.5)
        self.appear()
    def appear(self):
        random_x=random.randint(-380,380) 
        random_y=random.randint(-300,300) 
        self.goto(random_x,random_y)

        