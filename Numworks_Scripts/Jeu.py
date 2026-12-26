#J'ai fait ça super vite en cours car je m'ennuyais, à ne pas prendre au sérieux
from math import *
from turtle import *
from ion import *
from kandinsky import *
from random import *


write("but : faire des \n cercles sans \n toucher de rectangles")
while True :
  
  aa=choice([0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1])
  if keydown(KEY_RIGHT)==True :
    pendown()
    forward(10)
  if keydown(KEY_LEFT)==True :
    backward(10)
  if keydown(KEY_UP)==True :
    setheading(90)
    forward(10)
    setheading(0)
  if keydown(KEY_DOWN)==True :
    setheading(-90)
    forward(10)
    setheading(0)
  if keydown(KEY_OK)==True :
    circle(10)
  fill_rect(aa*randint(1,300),aa*randint(1,300),aa*randint(1,150),aa*randint(1,150),color(randint(1,255),randint(1,255),randint(1,255)))  
  #if distance(0,0)<position() :
  #  if get_pixel(0,1) != color(255,255,255) :
  #    write("Fin")
  



