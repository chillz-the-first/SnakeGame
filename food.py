"""
Food module: Implements the food object that the snake eats.
The Food class extends Turtle and places itself at random positions inside the game area.
"""

from turtle import Turtle
import random

class Food(Turtle):
    """
    A food object represented by a small green circle. The object can refresh itself
    by teleporting to a new random location inside the game window bounds.
    """
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.color("green")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed(0)
        self.refresh()

    def refresh(self):
        """
        Move the food to a new random location within the visible game area.
        Uses ranges that keep the food on-screen given the current window size.
        """
        randomX = random.randint(-280, 280)
        randomY = random.randint(-280, 265)
        self.goto(randomX, randomY)