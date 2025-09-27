import time
from turtle import Turtle, Screen
from snake import Snake

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0) #Stops screen from auto-refresh
snake = Snake()

screen.listen() #listen to keystrokes
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update() #Tells screen to update
    time.sleep(0.1) #Add 0.1-second delay after each segment moves
    snake.move_forward()






screen.exitonclick()
