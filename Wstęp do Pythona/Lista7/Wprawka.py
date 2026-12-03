plik = open('popularne_slowa2023.txt', 'r', encoding="utf-8")
wiersze = set(plik.read().splitlines())
dlugosci = {}
litery = {}
pierwsze = {}
ostatnie = {}
prefixy_2 = {}
prefixy_3 = {}
suffixy_2 = {}
suffixy_3 = {}

for wiersz in wiersze:
    dlugosc = len(wiersz)
    dlugosci[dlugosc] = dlugosci.get(dlugosc, 0) + 1

    for litera in wiersz:
        litery[litera] = litery.get(litera, 0) + 1

    pierwsza = wiersz[0]
    pierwsze[pierwsza] = pierwsze.get(pierwsza, 0) + 1

    ostatnia = wiersz[-1]
    ostatnie[ostatnia] = ostatnie.get(ostatnia, 0) + 1

    prefix_2 = wiersz[:2:]
    prefix_3 = wiersz[:3:]
    prefixy_2[prefix_2] = prefixy_2.get(prefix_2, 0) + 1
    prefixy_3[prefix_3] = prefixy_3.get(prefix_3, 0) + 1

    suffix_2 = wiersz[-2::]
    suffix_3 = wiersz[-3::]
    suffixy_2[suffix_2] = suffixy_2.get(suffix_2, 0) + 1
    suffixy_3[suffix_3] = suffixy_3.get(suffix_3, 0) + 1


stats = open('stats.txt', 'w', encoding="utf-8")

stats.write('Wystapienia liter:\n\n')

for wiersz in litery:
    stats.write(f'{str(wiersz)} - {str(litery[wiersz])}\n')

stats.write('\nDlugości:\n\n')

for wiersz in dlugosci:
    stats.write(f'{str(wiersz)} liter - {str(dlugosci[wiersz])}\n')

stats.write('\nLitery na początku wyrazów:\n\n')

for wiersz in pierwsze:
    stats.write(f'{str(wiersz)} - {str(pierwsze[wiersz])}\n')

stats.write('\nLitery na końcu wyrazów:\n\n')

for wiersz in ostatnie:
    stats.write(f'{str(wiersz)} - {str(ostatnie[wiersz])}\n')

stats.write('\nNajczęstszy prefix 2 literowy:\n')
#stats.write(f'{str((prefixy_2))}\n\n')
stats.write(f'{str(max(prefixy_2, key=prefixy_2.get))}\n\n')

stats.write('\nNajczęstszy prefix 3 literowy:\n')
#stats.write(f'{str((prefixy_3))}\n\n')
stats.write(f'{str(max(prefixy_3, key=prefixy_3.get))}\n\n')

stats.write('\nNajczęstszy suffix 2 literowy:\n')
stats.write(f'{str(max(suffixy_2, key=suffixy_2.get))}\n\n')

stats.write('\nNajczęstszy suffix 3 literowy:\n')
stats.write(f'{str(max(suffixy_3, key=suffixy_3.get))}\n\n')