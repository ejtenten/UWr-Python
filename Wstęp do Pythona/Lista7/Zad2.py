from turtle import *
from random import randint

colormode(255)
tracer(0,0)
pu()

def kwadrat(x, y, kolor):
    goto(x, y)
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

piksele_lista = []
for i in range(wysokosc):
    for j in range(szerokosc):
        piksele_lista.append([i, j])

while piksele_lista != []:
    los_wys = randint(0, wysokosc)
    while los_wys not in (para[0] for para in piksele_lista):
        los_wys = randint(0, wysokosc)

    los_szer = randint(0, szerokosc)
    while [los_wys, los_szer] not in piksele_lista:
        los_szer = randint(0, szerokosc)

    piksele_lista.remove([los_wys, los_szer])
    #print(piksele_lista)
    wiersz = wiersze[los_wys]
    kolor = wiersz.split(' ')
    kolor = eval(kolor[los_szer].replace('.0', ''))

    kwadrat(-400 + (los_szer * bok_szer), 400 - (los_wys * bok_wys), kolor)

    if randint(0, 10) == 6:
        update()

done()