def pierwsza(liczba):
   prime = True
   if liczba < 2:
      return False
   for i in range(2, liczba):  
      if liczba % i == 0:  
         prime = False
         break  
   return prime 

def na_zbior(liczba):
    zbior = set([])
    for i in range(1, liczba):
        if liczba % i == 0 and pierwsza(i):
            zbior.add(i)
    return zbior

print(na_zbior(21))