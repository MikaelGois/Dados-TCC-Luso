# T2 - media de tres notas, aprovado / recuperacao / reprovado
n1 = float(input())
n2 = float(input())
n3 = float(input())
media = (n1 + n2 + n3) / 3

if media >= 6:
    print("aprovado")
elif media >= 4:
    print("recuperacao")
else:
    print("reprovado")
