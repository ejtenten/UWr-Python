class ListItem :
    def __init__ ( self , value ):
        self.val = value
        self.next = None

def dopisz_liste(glowa, druga):
    if glowa is None:
        return druga
    if druga is None:
        return glowa

    biezacy = glowa
    while biezacy.next is not None:
        biezacy = biezacy.next

    biezacy.next = druga
    return glowa