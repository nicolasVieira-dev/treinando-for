lista1 = []
lista2 = []
lista3 = []


for i in range(100):
    numero = int(input("Digite numeros para adicionar na lista 1 (Digite 0 para parar)"))
    if numero == 0:
        break
    else:
        lista1.append(numero)

for i in range(100):
    numero = int(input("Digite numeros para adicionar na lista 2 agora (Digite 0 para parar)"))
    if numero == 0:
        break
    else:
        lista2.append(numero)

for numeroL1 in lista1:
    for numeroL2 in lista2:
     if numeroL1 == numeroL2:
        break
    else:
        lista3.append(numeroL1)

for numeroL2 in lista2:
    for numeroL1 in lista1:
     if numeroL2 == numeroL1:
        break
    else:
        lista3.append(numeroL2)

print(f"lista dos numeros que não se repetem é: {lista3}")
        