from turtle import *

colormode(255)
tracer(0,0)
pu()

def kwadrat(kolor):
    setheading(0)
    fillcolor(kolor)
    pd()
    begin_fill()
    for _ in range(2):
        fd(bok_wys)
        right(90)
        fd(bok_szer)
        right(90)
    end_fill()
    pu()

plik = open('obraz2.txt', 'r')
wiersze = plik.readlines()
szerokosc = 0
wysokosc = 0
temp = 0

for wiersz in wiersze:
    temp = 0
    for _ in wiersz.split(' '):
        temp += 1
    if temp > szerokosc:
        szerokosc = temp
    wysokosc += 1

bok_szer = round(800 / szerokosc, 5)
bok_wys = round(800 / szerokosc, 5)

wys = 0
for wiersz in wiersze:
    szer = 0
    piksele = wiersz.split(' ')
    for px in piksele:
        px = px.replace('.0', '')
        kolor = eval(px)
        goto(-400, 400)
        setheading(0)
        fd(szer * bok_szer)
        setheading(270)
        fd(wys * bok_wys)
        kwadrat(kolor)
        szer += 1
    wys += 1

done()