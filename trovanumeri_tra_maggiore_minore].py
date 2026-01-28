#Creare una funzione che permette di caricare i dati numerici in una lista e permette di individuare il maggiore e il minore e di stampare tutti i numeri della lista che sono compresi tra il maggiore e il minore.


lista = []

def inserisci_numeri():
    while True:
        valore = input("Inserisci un numero (o scrivi 'stop' per terminare): ")
        if valore.lower() == "stop":
            break
        elif valore.isdigit() or (valore.startswith('-') and valore[1:].isdigit()):
            lista.append(int(valore))
        else:
            print("Errore: inserisci solo numeri o 'stop'.")
    if not lista:
        print("Nessun numero inserito.")
    return

def trova_maggiore():
    maggiore = lista[0]
    for numero in lista:
        if numero > maggiore:
            maggiore = numero
    return maggiore

def trova_minore():
    minore = lista[0]
    for numero in lista:
        if numero < minore:
            minore = numero
    return minore

def trova_numeri_nel_mezzo(maggiore, minore):
    for numero in lista:
        if numero < maggiore and numero > minore:
            print ("I numeri compresi tra", minore,"e", maggiore, "sono:", numero)
    return

inserisci_numeri()
maggiore = trova_maggiore()
minore = trova_minore()
print("Il numero maggiore è:", trova_maggiore())
print("Il numero minore è:", trova_minore())
trova_numeri_nel_mezzo(maggiore,minore)