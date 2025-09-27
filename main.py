from turtle import Turtle, Screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")

t1= Turtle()
t2 = Turtle()
t3 = Turtle()
t1.shape("square")
t2.shape("square")
t3.shape("square")
t1.color("white")
t2.color("red")
t3.color("blue")
t1.setpos(0, 0)
t2.setpos(20, 0)
t3.setpos(40, 0)



screen.exitonclick()
