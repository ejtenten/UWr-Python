def podziel(s):
    lista = []
    wyraz = ''
    poprzedni_normalny = True
    for znak in s:
        if not znak.isspace() and poprzedni_normalny:
            wyraz += znak
        elif not znak.isspace() and not poprzedni_normalny:
            wyraz += znak
            poprzedni_normalny = True
        elif znak.isspace() and poprzedni_normalny:
            lista.append(wyraz)
            wyraz = ''
            poprzedni_normalny = False

    lista.append(wyraz)
    return(lista)

print(podziel('meow  aa HEJ   Co tAm'))