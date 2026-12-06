# T4 - maior e menor de uma sequencia
n = int(input())
valores = []
for i in range(n):
    valores.append(int(input()))

maior = valores[0]
menor = valores[0]
for i in range(1, len(valores)):
    if valores[i] > maior:
        maior = valores[i]
    if valores[i] < menor:
        menor = valores[i]

print(maior)
print(menor)
