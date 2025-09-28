from turtle import Turtle
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20

class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        for pos in STARTING_POSITIONS:
            self.add_segment(pos)

    def add_segment(self, position):
        new_seg = Turtle("square")
        new_seg.penup()
        new_seg.color("white")
        new_seg.goto(position)
        self.segments.append(new_seg)

    def extend(self):
        #add new segment at the tail
        self.add_segment(self.segments[-1].position()) #Passes position of last segment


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
        self.head.forward(MOVE_DISTANCE) # moving first segment forward

    def right(self):
        if self.head.heading() != 0 and self.head.heading() != 180:
            self.head.setheading(0)
    def up(self):
        if self.head.heading() != 90 and self.head.heading() != 270:
            self.head.setheading(90)
    def left(self):
        if self.head.heading() != 180 and self.head.heading() != 0:
            self.head.setheading(180)
    def down(self):
        if self.head.heading() != 270 and self.head.heading() != 90:
            self.head.setheading(270)

