#Scrivere un programma che prende in input N numeri e individua il maggiore tra questi
q=int(input("Inserisci quanti numeri inserire: "))
for i in range(0,q):
    n=eval(input("Inserisci numero: "))
    if i == 0:
        max= n
    if n>max:
        max=n
print("Il maggiore è",max)