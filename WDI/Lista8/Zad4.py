class ListItem :
    def __init__ ( self , value ):
        self.val = value
        self.next = None

def usun_wartosc(glowa, wartosc):
    while glowa is not None and glowa.val == wartosc:
        glowa = glowa.next
        
    if glowa is None:
        return None

    biezacy = glowa
    while biezacy.next is not None:
        if biezacy.next.val == wartosc:
            biezacy.next = biezacy.next.next
        else:
            biezacy = biezacy.next

    biezacy.next = None
    return glowa