# T6 - dois contadores independentes
class Contador:
    def __init__(self, inicio):
        self.valor = inicio

    def incrementar(self):
        self.valor = self.valor + 1

    def obter(self):
        return self.valor


c1 = Contador(0)
c1.incrementar()
print(c1.obter())
c1.incrementar()
print(c1.obter())

c2 = Contador(10)
print(c2.obter())
