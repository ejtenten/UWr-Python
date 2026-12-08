class ListItem :
    def __init__ ( self , value ):
        self.val = value
        self.next = None

def usun_ost(glowa):
    if glowa is None or glowa.next is None:
        return None

    biezacy = glowa
    while biezacy.next.next is not None:
        biezacy = biezacy.next

    biezacy.next = None

    return glowa