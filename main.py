import time
from turtle import Screen
from food import Food
from snake import Snake
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0) #Stops screen from auto-refresh

snake = Snake()
food = Food()
score = Scoreboard()

screen.listen() #listen to keystrokes
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update() #Tells screen to update
    time.sleep(0.1) #Add 0.1-second delay for each update
    snake.move_forward()

    #Detect collision with food
    if snake.head.distance(food) < 15: #Checks if snake head is 15 px or less away from the food
        food.refresh()
        score.increase_score()






screen.exitonclick()
