def trovavocali(p):
    """Restituisce una tupla (conteggio_vocali, stringa_vocali_trovate).

    Esempio: (3, 'aio')
    """
    p = (p or "").lower()
    vocali = "aeiou"
    v = 0
    vt = ""
    for elem in p:
        if elem in vocali:
            v += 1
            vt += elem
    return v, vt


def contaparole(p):
    """Conta parole usando split(). Restituisce 0 per stringhe vuote o solo spazi."""
    if not p or p.strip() == "":
        return 0
    return len(p.split())


if __name__ == "__main__":
    while True:
        parola = input("inserisci una parola: ")
        scelta = input("1.Trova vocali\n2.Conta parole\n3.Uscire\n").strip()
        if scelta == "3":
            print("Uscita.")
            break
        elif scelta == "1":
            v, vt = trovavocali(parola)
            print("la frase contiene " + str(v) + " vocali: " + vt)
        elif scelta == "2":
            y = contaparole(parola)
            print("la frase contiene " + str(y) + " parole")
        else:
            print("Scelta non valida, riprova.")