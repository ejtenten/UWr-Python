# Liczba porownan to C(n + 1) bo sprawdzamy 2 razy n/2 i potem jeden raz na koniec


from wdi import *

def algorytm(n, A):
    if n == 1:
        return A[0]

    srodek = (n + 1) // 2
    A1 = Array(srodek)
    A2 = Array(n - srodek)

    for i in range(srodek):
        A1[i] = A[i]
    for i in range(n - srodek):
        A2[i] = A[srodek + i]

    lewa = algorytm(srodek, A1)
    prawa = algorytm(n - srodek, A2)

    if lewa > prawa:
        return prawa
    return lewa

n = int(input('Podaj n: '))
A = Array(n)
for i in range(n):
    A[i] = int(input(f'Podaj wartość {i}: '))
print(f'Najmniejsza to {algorytm(n, A)}')