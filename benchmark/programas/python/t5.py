# T5 - maximo divisor comum por funcao propria
def mdc(a, b):
    while b != 0:
        r = a % b
        a = b
        b = r
    return a


a = int(input())
b = int(input())
print(mdc(a, b))
