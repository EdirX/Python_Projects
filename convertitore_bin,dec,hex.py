#funzioni per convertire manualmente in binario e esadecimale
def decimale_a_binario(n):
    if n == 0:
        return "0"
    binario = ""
    numero = abs(n)
    while numero > 0:
        binario = str(numero % 2) + binario
        numero //= 2
    return "-" + binario if n < 0 else binario

def decimale_a_esadecimale(n):
    if n == 0:
        return "0"
    cifre_hex = "0123456789ABCDEF"
    esadecimale = ""
    numero = abs(n)
    while numero > 0:
        esadecimale = cifre_hex[numero % 16] + esadecimale
        numero //= 16
    return "-" + esadecimale if n < 0 else esadecimale

#funzione principale per convertire tra le basi
def convertitore():
    try:
        data = input("Scrivi il dato da convertire: ")
        base_input = input("In quale base è il dato inserito? (binario/decimale/esadecimale): ").lower()
        
        # Converti prima l'input in decimale
        if base_input == "decimale":
            numero_decimale = int(data)
        elif base_input == "binario":
            # Verifica che l'input contenga solo 0 e 1
            if not all(bit in '01' for bit in data.replace("-", "", 1)):
                raise ValueError("Numero binario non valido")
            numero_decimale = int(data, 2)
        elif base_input == "esadecimale":
            # Verifica che l'input contenga solo caratteri esadecimali validi
            if not all(c in '0123456789ABCDEFabcdef' for c in data.replace("-", "", 1)):
                raise ValueError("Numero esadecimale non valido")
            numero_decimale = int(data, 16)
        else:
            print("Base di input non riconosciuta. Per favore scegli tra binario, decimale o esadecimale.")
            return

        print(f"\nRisultati della conversione:")
        print(f"Binario: {decimale_a_binario(numero_decimale)}")
        print(f"Decimale: {numero_decimale}")
        print(f"Esadecimale: {decimale_a_esadecimale(numero_decimale)}")
    except ValueError as e:
        if str(e).startswith("Numero"):
            print(f"Errore: {str(e)}")
        else:
            print("Errore: Formato numero non valido per la base selezionata.")

if __name__ == "__main__":
    convertitore()
