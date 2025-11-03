import turtle
import random
t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

colors = ["red", "orange", "yellow", 'purple', 'green' , 'blue']
#color1= random.shuffle(colors)
#color2=random.shuffle(colors1)
#color3=random.shuffle(colors2)
t.goto(200, 200)
for i in range (50):
    t.color(colors[i % 5])#
    t.forward(200)#
    t.left(50)#

t.goto(-200, 200)

for i in range (60):
    t.color(colors[i % 2+2])#
    t.forward(200)#
    t.left(184)#
    
t.goto(-200, -200)    
for i in range (80):
    t.color(colors[i % 2+3])#
    t.forward(200)#
    t.left(89)#
    
t.goto(200,- 200) 
for i in range (20):
    t.color(colors[i % 6])#
    t.forward(200)#
    t.left(111)#
    
    
for i in range (60):
    t.color(colors[i % 2+2])#
    t.forward(200)#
    t.left(184)#
