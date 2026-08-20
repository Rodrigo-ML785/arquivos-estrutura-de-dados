class Cachorro:
    def __init__(self, nome: str, idade: int, peso: float):
        self.nome = nome
        self.idade = idade
        self.peso = peso

    def __repr__(self):
        formato = f'{self.nome}, ' + \
                  f'{self.idade} anos, ' + \
                  f'{self.peso:.2f}kg'
        return formato

    def latir(self, intensidade=2):
        print('Au' * intensidade)

        
def main():
    nome = input("nome? ")
    idade = int(input("idade? "))
    peso = float(input("peso? "))
    c1 = Cachorro(nome, idade, peso)
    #c1 = Cachorro("Totó", 5, 40.5)
    print(c1)
    c1.latir()
    c1.latir(5)
    c1.peso = 25

    
if __name__ == "__main__":
    main()
