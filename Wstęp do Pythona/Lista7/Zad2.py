from turtle import *
from random import randint

bok = 30
linia = 0
colormode(255)
tracer(0,0)
pu()
goto(-300, 300)

def kwadrat(kolor):
    setheading(0)
    fillcolor(kolor)
    pd()
    begin_fill()
    for _ in range(4):
        fd(bok)
        right(90)
    end_fill()
    pu()
    if randint(1, 5) == 3:
        update()

plik = open('obraz.txt', 'r')
wiersze = plik.readlines()

for wiersz in wiersze:
    piksele = wiersz.split(' ')
    goto(-300, 300 - (linia * 30))
    for px in piksele:
        px = px.replace('.0', '')
        kolor = eval(px)
        kwadrat(kolor)
        fd(30)
    linia += 1

done()