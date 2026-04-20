from turtle import Turtle
class Snake:
    def __init__(self):
        self.turtles=[]
        self.position=[(-40,0),(-20,0),(0,0)]
        self.create_snake()
        self.head=self.turtles[-1]
    def create_snake(self):
        for i in range(len(self.position)):
            new_turtles=Turtle('square')
            new_turtles.color('white')
            new_turtles.penup()
            new_turtles.goto(self.position[i])
            self.turtles.append(new_turtles)
    def extend(self):
        new_segment=Turtle('square')
        new_segment.color('white')
        new_segment.penup()
        new_segment.goto(self.turtles[0].pos())
        self.turtles.insert(0,new_segment)


    def move(self):
        for i in range(len(self.turtles)-1):
            self.turtles[i].goto(self.turtles[i+1].pos())    
        self.turtles[-1].forward(20)       
    def up(self):
        self.turtles[-1].setheading(90)  
    def down(self):
        self.turtles[-1].setheading(270)  
    def right(self):
        self.turtles[-1].setheading(0) 
    def left(self):
        self.turtles[-1].setheading(180)     
