#Balazs: Hattér, Haz
#Zalan: Autó, Út
import turtle
import turtle as t
t.speed(5)


t.bgcolor("lightblue")
t.penup()
t.goto(-300, -0)
t.pendown()

i=0
turtle.fillcolor("white")
turtle.begin_fill()
while i<4:
    t.forward(200)
    t.left(90)
    i+=1
turtle.end_fill()
t.left(90)
t.forward(200)

turtle.fillcolor("red")
turtle.begin_fill()
t.right(30)
t.forward(200)
t.right(120)
t.forward(200)
turtle.end_fill()

t.done()