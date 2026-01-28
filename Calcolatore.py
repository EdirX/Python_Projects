#Dati in input dei numeri individuare i numeri pari e contare quanti sono

p = 0  
pari = ""  
d = 0
dispari = ""

while True:
    n = int(input("Inserisci numero oppure -1 per terminare: "))
    if n == -1:
        if p == 0 and d == 0:
            print("non hai messo numeri")
        break
    
    #numeri pari
    if n % 2 == 0:
        p = p + 1
        if pari:
            pari = pari + "-" + str(n)
        else:
            pari = str(n)

    #numeri dispari
    else:
        d = d + 1
        if dispari:
            dispari = dispari + "-" + str(n)
        else:
            dispari = str(n)

if p+d > 0:
    if p == 0:
        print("Non ci sono numeri pari")
    elif p == 1:
        print("C'è 1 numero pari")
        print("Il numero pari è", pari)
    else:
        print("Ci sono", p, "numeri pari.")
        print("I numeri pari sono", pari)

    if d == 0:
        print("Non ci sono numeri dispari")
    elif d == 1:
        print("C'è 1 numero dispari")
        print("Il numero dispari è", dispari)
    else:
        print("Ci sono", d, "numeri dispari.")
        print("I numeri dispari sono", dispari)