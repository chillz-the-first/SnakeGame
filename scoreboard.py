"""
Scoreboard module: Shows and updates the player's score using a Turtle.
"""

from turtle import Turtle

class Scoreboard(Turtle):
    """
    A simple scoreboard that inherits from Turtle to display text on the screen.

    Methods
    -------
    increase_score():
    Increments the internal score counter and updates the displayed value.

    display_score():
    Clears previous text and writes the current score at the top of the screen.

    game_over():
    Displays a "GAME OVER" message in the middle of the screen.
    """
    def __init__(self):
        super().__init__()
        self.penup()
        self.color("white")
        self.score = 0
        self.goto(0, 280)
        # self.pendown()
        self.hideturtle()
        self.display_score()

    def increase_score(self):
        self.score += 1
        self.display_score()

    def display_score(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=("Courier", 16, "normal"))

    def game_over(self):
        self.goto(0, 0)
        self.write(f"GAME OVER", align="center", font=("Courier", 16, "normal"))