#Creare una funzione che permette di caricare in un dizionario gli alunni e i voti degli alunni e una funzione che permette di cercare un utente e relativo voto/i. 

def carica_alunni():
    alunni = {}
    while True:
        nome = input("Inserisci il nome dell'alunno (o 'fine' per terminare): ")
        if nome.lower() == 'fine':
            break

        try:
            voto = float(input(f"Inserisci il voto di {nome}: "))
        except ValueError:
            print("Errore: inserisci un numero valido per il voto.")
            continue

        if nome in alunni:
            alunni[nome].append(voto)
        else:
            alunni[nome] = [voto]
    return alunni


def cerca_alunno(alunni, nome):
    if nome in alunni:
        return alunni[nome]
    else:
        print("Alunno non trovato.")
        return None


alunni = carica_alunni()
nome = input("Inserisci il nome da cercare: ")
voti = cerca_alunno(alunni, nome)
if voti:
    print(f"I voti di {nome} sono: {voti}")
