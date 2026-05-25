lista_de_numeros = [12, 15, 7, 9, 27, 34]
numero = int(input("Digite um numero inteiro: "))

encontrado = False

for i in range(len(lista_de_numeros)):
    if numero == lista_de_numeros[i]:
        pos = i + 1
        print(f"O número {numero} está na lista e está localizado na posição {pos}")
        encontrado = True
        break 

if not encontrado:
    print(f"O número {numero} não está na lista.")
    