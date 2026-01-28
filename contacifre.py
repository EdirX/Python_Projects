def conta_cifre(numero):
    numero = abs(numero)
    if numero == 0:
        return 1
    conteggio = 0
    while numero > 0:
        numero //= 10
        conteggio += 1
    return conteggio

if __name__ == "__main__":

    cifra = int(input("Inserisci un numero intero per contare le cifre: "))
    risultato = conta_cifre(cifra)
    print(f"Il numero di cifre in {cifra} è: {risultato}")