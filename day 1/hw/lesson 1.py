from turtle import *

#we want to paint a house

#step 1: draw a square
speed(30)
width(7)
color("peru")
begin_fill()
forward(200)
left(90)
forward(200)
left(90)
forward(200)
left(90)
forward(200)
left(90)
end_fill()
#end of square

#drawing a door

forward(70)
color("sienna")
begin_fill()
left(90)
forward(120)   #height of the door
right(90)
forward(60)
right(90)
forward(120)
end_fill()
#end of door

penup()
goto(200, 200)
pendown()


#start of roof
color("red")
begin_fill()
right(150)
forward(200)
left(120)
forward(200)
end_fill()
#end of roof


#start of window
penup()
goto(140,120)
pendown()

color("blue")
begin_fill()
left(210)
forward(50)
left(270)
forward(50)
left(270)
forward(50)
left(270)
forward(50)
end_fill()


penup()
goto(60,120)
pendown()

color("blue")
begin_fill()
begin_fill()
left(270)
forward(50)
left(90)
forward(50)
left(90)
forward(50)
left(90)
forward(50)
end_fill()

#end of homework



#lets do extra work

penup()
goto(0,0)
pendown()

#grass
color("green")
left(180)
forward(400)

penup()
goto(200,0)
pendown()

left(180)
forward(200)


#grass done

penup()
goto(-120, 0)
pendown()

color("brown")
left(90)
forward(50)
right(90)
forward(50)
left(180)
forward(100)
right(180)
#table done


forward(20)
left(90)
color("cyan")
begin_fill()
forward(20)
right(90)
forward(10)
right(90)
forward(20)
right(90)
forward(10)
end_fill()
#glass of water done


penup()
goto(-400,350)
pendown()

#start of sun
color('yellow')
begin_fill()
left(90)
forward(60)
right(90)
forward(60)
right(90)
forward(60)
right(90)
forward(60)
end_fill()
#end of sun

penup()
goto(-400,-10)
pendown()

color("green")
forward(800)

penup()
goto(-350,-20)
pendown()

forward(700)

penup()
goto(-300,-30)
pendown()

forward(600)

penup()
goto(-200,-40)
pendown()

forward(400)

penup()
goto(-100,-50)
pendown()

forward(200)

penup()
goto(300,10)
pendown()


color('brown')
begin_fill()
left(90)
forward(170)
right(90)
forward(20)
right(90)
forward(170)
right(90)
forward(20)
end_fill()

penup()
goto(300,180)
pendown()

color('green')
begin_fill()
forward(50)
right(180)
forward(120)
left(90)
forward(40)
right(90)
forward(40)
left(90)
forward(40)
left(90)
forward(40)
right(90)
forward(40)
left(90)
forward(120)
left(90)
forward(40)
right(90)
forward(40)
left(90)
forward(40)
right(90)
right(180)
forward(40)
left(270)
forward(40)
end_fill()

penup()
goto(140,145)
pendown()

color('cyan')
left(90)
forward(50)
right(180)
forward(25)
right(90)
forward(25)
right(180)
forward(50)


penup()
goto(60,145)
pendown()

left(270)
forward(50)
right(180)
forward(25)
right(90)
forward(25)
right(180)
forward(50)


exitonclick()

