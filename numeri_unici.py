# Funzione per inserire numeri unici
def inserisci_numeri():
    numeri = []  # lista vuota dove salveremo i numeri

    while True:
        n = input("Inserisci un numero (oppure scrivi 'stop' per terminare): ")

        if n == "stop":  # se scrivi stop, esce dal ciclo
            break

        # controlla che l'input sia composto solo da cifre
        if not n.isdigit():
            print("Errore: puoi inserire solo numeri!")
            continue  # salta al prossimo giro del ciclo

        # aggiunge solo se non è già presente
        if n not in numeri:
            numeri.append(n)
        else:
            print("Numero già inserito, riprova.")

    # uniamo i numeri con "-" e restituiamo la stringa
    stringa_numeri = "-".join(numeri)
    return stringa_numeri


# Funzione per cercare la posizione di un numero
def cerca_numero(stringa, numero):
    lista = stringa.split("-")  # separa la stringa in una lista di numeri

    if numero in lista:
        posizione = lista.index(numero) + 1  # +1 perché le posizioni partono da 1
        print("Esiste e si trova nella posizione", posizione)
    else:
        print("Il numero non esiste.")


# PROGRAMMA PRINCIPALE
numeri_stringa = inserisci_numeri()
print("Hai inserito:", numeri_stringa)

# ora chiediamo un numero da cercare
n_cerca = input("Inserisci un numero da cercare: ")

# controllo che sia un numero valido
if n_cerca.isdigit():
    cerca_numero(numeri_stringa, n_cerca)
else:
    print("Errore: puoi cercare solo numeri!")
