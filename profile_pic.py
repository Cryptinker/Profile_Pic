import turtle

BLACK = '#090909'
WHITE = '#EEEEEE'
GREEN = '#B7FF36'

screen = turtle.Screen()
screen.setup(800,800)
screen.bgcolor(BLACK)
screen.title("CrypTinker Logo")

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(5)

def polygon(points, color):
    pen.penup()
    pen.goto(points[0])
    pen.color(color)
    pen.pendown()
    pen.begin_fill()

    for point in points[1:]:
        pen.goto(point)

    pen.goto(points[0])
    pen.end_fill()
    pen.penup()

def line(start, end, color, width):
    pen.penup()
    pen.goto(start)
    pen.pencolor(color)
    pen.pensize(width)
    pen.pendown()
    pen.goto(end)
    pen.penup()

#Hood
polygon([(0,200),
         (110,155),
         (175,0),
         (80,-95),
         (-80, -95),
         (-175,0),
         (-110,155)],
        WHITE)
#Mask
polygon([(0,155),
         (85, 115),
         (115, 15),
         (55, -45),
         (-55, -45),
         (-115, 15),
         (-85, 115)],
        BLACK)

#LEFT EYE
line((-85, 75), (-5, 50), GREEN, 12)
line((-5,50), (-75,25), GREEN, 12)

#RIGHT EYE
line((85, 75), (5, 50), GREEN, 12)
line((5,50), (75,25), GREEN, 12)

#Mouth
for x in range(-40, 41,25):
    line((x,-15), (x+12, -15), WHITE, 8)

#Channel Name
pen.goto(0, -210)
pen.color(WHITE)
pen.write(
    'CrypTinker',
    align='center',
    font=("Courier", 42, "bold")
)

screen.mainloop()
