from wdi import *

def bombelek():
    n = int(input('Podaj ilość cyfr: '))
    A = Array(n)
    for i in range(n):
        x = int(input(f'Podaj liczbę {i}: '))
        A[i] = x

    for i in range(n):
        for j in range(n):
            if j != 0:
                if A[j] < A[j - 1]:
                    temp = A[j - 1]
                    A[j - 1] = A[j]
                    A[j] = temp

    for i in range(n):
        print(A[i])

bombelek()