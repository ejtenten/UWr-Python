class ListItem :
    def __init__ ( self , value ):
        self.val = value
        self.next = None

def dopisz(glowa, wartosc):
    nowy = ListItem(wartosc)

    if glowa is None:
        return nowy

    biezacy = glowa
    while biezacy.next is not None:
        biezacy = biezacy.next

    biezacy.next = nowy
    return glowa