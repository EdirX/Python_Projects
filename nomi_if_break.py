nomi=""
nome=""
while nome!="n":
    nome=input("Inserisci nome oppure n per terminare: ")
    if nome == "n" or nome == "N":
        break
    else:
        nomi=nomi + "-" + nome
print(nomi) 
