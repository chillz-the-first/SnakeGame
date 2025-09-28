"""
Main entry point for the Snake game.
Sets up the Turtle screen, creates the game objects (Snake, Food, Scoreboard),
binds keyboard handlers, and runs the main game loop.
"""

import time
from turtle import Screen
from food import Food
from snake import Snake
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0) # Stops the screen from auto-refreshing; we call screen.update() manually

# Game objects
snake = Snake()
food = Food()
score = Scoreboard()

screen.listen() #listen to keystrokes
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

def food_collision():
    """
    Check for collision between the snake head and the food.
    If the head is within a small threshold of the food, consider it eaten:
    - move (refresh) the food to a new random position
    - increase the scoreboard
    - extend the snake by one segment
    """
    if snake.head.distance(food) < 15: #Checks if snake head is 15 px or less away from the food
        food.refresh()
        score.increase_score()
        snake.extend()


def wall_collision():
    """
    Check whether the snake head has collided with the screen bounds.

    Returns:
    bool: True if the head is outside the safe bounds, False otherwise.
    """
    x = snake.head.xcor()
    y = snake.head.ycor()
    # return x > 280 or x < -280 or y > 260 or y < -260
    return not (-285 <= x <= 285 and -285 <= y <= 285)

# Main game loop
game_is_on = True
while game_is_on:
    screen.update() # Manually update the screen since tracer(0) is set
    time.sleep(0.1) # Delay to control game speed
    snake.move_forward()

    #Detect collision with food
    food_collision()

    #Detect collision with wall
    if wall_collision():
        game_is_on = False
        score.game_over()

    # Detect collision with tail (ignore head at index 0)
    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_is_on = False
            score.game_over()



screen.exitonclick()
