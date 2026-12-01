class Caneta:
    def __init__(self,cor='azul'):
        self.cor=cor
        self.tampado = True

    def escrever(self):
      pass

c1 = Caneta('azul')
c2 = Caneta('preta')

c1.escrever('olá')
