from turtle import Turtle,Screen
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.score=0
        self.penup()
        self.color('white')
        self.goto(0,260)
        self.update_scoreboard()
    def update_scoreboard(self):
        self.write(f'Score {self.score}',align='center',font=('Arial',25,'normal'))
    
    def icrease_score(self):
        self.score+=1
        self.clear()
        self.update_scoreboard()
    def game_over(self):
        self.screen.bgcolor('darkred') 
        self.goto(0,0)  
        self.write(f"Game Over\nFinal score: {self.score}", align="center", font=('Arial', 24, "normal")) 

