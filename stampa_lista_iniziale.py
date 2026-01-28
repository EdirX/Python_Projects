#Creare una funzione che permette di caricare dei nomi in una lista, stampare una lista di nomi che iniziano con una lettera presa in input dall'utente.

def carica_e_filtra_nomi():
    # Lista per memorizzare i nomi
    nomi = []
    
    # Caricamento nomi nella lista
    while True:
        nome = input("Inserisci un nome (premi invio senza scrivere nulla per terminare): ")
        if nome == "":
            break
        nomi.append(nome)
    
    # Input della lettera per il filtro
    lettera = input("Inserisci la lettera iniziale per filtrare i nomi: ").upper()
    
    # Filtraggio e stampa dei nomi che iniziano con la lettera specificata
    nomi_filtrati = [nome for nome in nomi if nome.upper().startswith(lettera)]
    
    # Stampa risultati
    if nomi_filtrati:
        print(f"\nNomi che iniziano con la lettera '{lettera}':")
        for nome in nomi_filtrati:
            print(nome)
    else:
        print(f"\nNessun nome trovato che inizia con la lettera '{lettera}'")

# Esecuzione della funzione
if __name__ == "__main__":
    carica_e_filtra_nomi() 