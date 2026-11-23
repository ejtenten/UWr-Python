from wdi import *

def selection_sort():
    n = int(input('Podaj ilość cyfr: '))
    A = Array(n)
    for i in range(n):
        x = int(input(f'Podaj liczbę {i}: '))
        A[i] = x

    for i in range(n):
        x = A[i]
        min = x
        min_indx = -1
        for j in range(i, n):
            if A[j] < min:
                min = A[j]
                min_indx = j
        if min_indx != -1:
            temp = A[i]
            A[i] = A[min_indx]
            A[min_indx] = temp
        print(A[i])

selection_sort() 
