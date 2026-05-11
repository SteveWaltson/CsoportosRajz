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



t.done()