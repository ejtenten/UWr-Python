plik = open('popularne_slowa2023.txt', 'r', encoding="utf-8")
wiersze = set(plik.read().splitlines())

sprawdzone = set([])

for wiersz in wiersze:
    if wiersz[::-1] in wiersze and wiersz[::-1] not in sprawdzone:
        print(wiersz, wiersz[::-1])
        sprawdzone.add(wiersz)


