#Balazs: Hattér, Haz
#Zalan: Autó, Út

import turtle as t
t.speed(0)
t.goto( -900, 0)
t.fillcolor("grey")
t.begin_fill()
t.forward(1800)
t.right(90)
t.forward(400)
t.right(90)
t.forward(1800)
t.right(90)
t.forward(400)
t.end_fill()
t.penup()
t.goto(0, -300)
t.pendown()
t.fillcolor("purple")
t.begin_fill()
t.right(90)
t.forward(200)
t.left(90)
t.forward(75)
t.left(90)
t.forward(200)
t.left(90)
t.forward(75)
t.end_fill()


t.done()