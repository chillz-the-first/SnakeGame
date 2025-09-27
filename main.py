import time
from turtle import Turtle, Screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0) #Stops screen from auto-refresh


starting_positions = [(0, 0), (-20, 0), (-40, 0)]
segments = []
for pos in starting_positions:
    t = Turtle("square")
    t.penup()
    # t.speed(1)
    t.color("white")
    t.goto(pos)
    segments.append(t)
    print("added segment")


def move_forward():
    """

    :return:
    :rtype:
    Moves the snake forward by
    """
    for seg_num in range(len(segments) - 1, 0, -1): #range(start= last element,stop= first element, step= decrement by 1)
        new_x = segments[seg_num - 1].xcor()
        new_y = segments[seg_num - 1].ycor()
        segments[seg_num].goto(new_x, new_y)
    segments[0].forward(20) #moving first segment forward

game_is_on = True
while game_is_on:
    screen.update() #Tells screen to update
    time.sleep(0.1) #Add 0.1-second delay after each segment moves
    move_forward()






screen.exitonclick()
