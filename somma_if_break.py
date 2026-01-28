somma=0
n=0
while n != -1:
    n= int(input("Inserisci numero o -1: "))
    if n == -1:
        break
    else:
        somma= somma + n
print(somma)