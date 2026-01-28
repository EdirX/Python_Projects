#Creare una funzione che permette di caricare i dati numerici in una lista. Sommare tutti i numeri della lista se la posizione e il contenuto della lista è pari. 

numeri=[]
while True:
    numero=input("Inserisci numero o Esc per terminare: ")
    if numero == "Esc":
        break
    numeri.append(int(numero))
#[1,5,8,2]
print("Lista numeri",numeri)
r={}
somma=0
for i in range(1,len(numeri),2):
    if numeri[i]%2 == 0:
        r[i+1]=numeri[i]
        somma= somma + numeri[i]
print("Posizione ------ Valore")
for elem in r:
    print(elem,"-------------->",r[elem])
print("La somma è",somma)