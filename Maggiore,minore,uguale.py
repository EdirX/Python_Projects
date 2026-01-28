def trova_maggiore_minore_uguali(numeri):
    # Se la lista è vuota
    if numeri == []:
        print("La lista dei numeri è vuota.")
        return None, None, []

    # Imposto il primo numero come punto di partenza
    maggiore = numeri[0]
    minore = numeri[0]

    # Trovo il maggiore e il minore
    for numero in numeri:
        if numero > maggiore:
            maggiore = numero
        if numero < minore:
            minore = numero

    # Trovo i numeri uguali
    uguali = []
    i = 0
    for numero1 in numeri:
        j = 0
        for numero2 in numeri:
            # Confronto ogni numero con tutti gli altri, ma evito di confrontarlo con sé stesso
            if i != j and numero1 == numero2 and numero1 not in uguali:
                uguali.append(numero1)
            j = j + 1
        i = i + 1

    return maggiore, minore, uguali


def main():
    # Raccolgo i numeri dall'utente
    n = int(input("Quanti numeri vuoi inserire? "))
    numeri = []

    contatore = 0
    while contatore < n:
        numero = float(input(f"Inserisci il numero {contatore + 1}: "))
        numeri.append(numero)
        contatore = contatore + 1

    # Calcolo i risultati
    maggiore, minore, uguali = trova_maggiore_minore_uguali(numeri)

    # Stampo i risultati
    if maggiore is not None:
        print(f"Il numero maggiore è: {maggiore}")
        print(f"Il numero minore è: {minore}")
        if uguali != []:
            print("I numeri uguali sono:", uguali)
        else:
            print("Non ci sono numeri uguali.")


if __name__ == "__main__":
    main()
