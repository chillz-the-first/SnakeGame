from turtle import Turtle
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()

    def create_snake(self):
        for pos in STARTING_POSITIONS:
            t = Turtle("square")
            t.penup()
            t.color("white")
            t.goto(pos)
            self.segments.append(t)

    def move_forward(self):
        """

        :return:
        :rtype:
        Moves the snake forward by
        """
        for seg_num in range(len(self.segments) - 1, 0, -1):  # range(start= last element,stop= first element, step= decrement by 1)
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(20)  # moving first segment forward