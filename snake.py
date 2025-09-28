"""
Snake module: Implements the Snake behaviour and movement logic.
Each segment is a Turtle square. The Snake class manages a list of segments,
handles movement, and provides directional control functions.
"""

from turtle import Turtle
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 20

class Snake:
    """
    Represents the snake as a list of Turtle segments.

    Attributes
    ----------
    segments : list
    A list of Turtle objects making up the snake body, with index 0 as the head.

    head : Turtle
    A convenience reference to segments[0] for quick access.
    """
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]

    def create_snake(self):
        """
        Create the initial snake using STARTING_POSITIONS by adding segments.
        """
        for pos in STARTING_POSITIONS:
            self.add_segment(pos)

    def add_segment(self, position):
        """
        Create a new segment (Turtle square) and append it to the segments list.

        Parameters
        ----------
        position : tuple
        (x, y) coordinates where the new segment will be placed.
        """
        new_seg = Turtle("square")
        new_seg.penup()
        new_seg.color("white")
        new_seg.goto(position)
        self.segments.append(new_seg)

    def extend(self):
        """
        Add a new segment to the tail of the snake. The new segment is created at the
        current position of the last segment so it appears to grow naturally when the
        snake moves.
        """
        self.add_segment(self.segments[-1].position()) #Passes position of last segment


    def move_forward(self):
        """
        Move the snake forward by moving each segment to the position of the segment
        in front of it, and then moving the head forward by MOVE_DISTANCE.
        """
        for seg_num in range(len(self.segments) - 1, 0, -1):  # start at last index, stop before 0
            new_x = self.segments[seg_num - 1].xcor()
            new_y = self.segments[seg_num - 1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        # Move the head forward after following segments have been updated
        self.head.forward(MOVE_DISTANCE)

    # Direction control methods: these update the head's heading unless the requested
    # direction is directly opposite the current heading (to avoid instant self-collision).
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

