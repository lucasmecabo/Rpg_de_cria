#Feito por Caio
class Personagem:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self._vida = vida
        self._vida_maxima = vida
        self._ataque = ataque

    def receber_dano(self, dano):
        dano = max(0, dano)
        self._vida = max(0, self._vida - dano)

    def receber_cura(self, quantidade):
        quantidade = max(0, quantidade)
        self._vida = min(self._vida_maxima, self._vida + quantidade)

    def calcular_dano(self):
        return self._ataque

    def atacar(self, alvo):
        dano = self.calcular_dano()
        alvo.receber_dano(dano)
        print(f"{self.nome} ataca {alvo.nome}!")

    def esta_vivo(self):
        return self._vida > 0

    def get_vida(self):
        return self._vida

    def __str__(self):
        return (f"{self.nome} | Vida: {self._vida}/"
                f"{self._vida_maxima} | Ataque: {self._ataque}")


class Mago(Personagem):
    def __init__(self, nome, vida, ataque):
        super().__init__(nome, vida, ataque)

    def atacar(self, alvo):
        dano = super().calcular_dano() + 5
        alvo.receber_dano(dano)
        print(f"{self.nome} lança bola de fogo em {alvo.nome}!")

    def __str__(self):
        return "Mago - " + super().__str__()


class Guerreiro(Personagem):
    def __init__(self, nome, vida, ataque):
        super().__init__(nome, vida, ataque)

    def atacar(self, alvo):
        dano = super().calcular_dano() + 3
        alvo.receber_dano(dano)
        print(f"{self.nome} solta um grito de guerra!")
        print(f"{self.nome} ataca {alvo.nome}!")

    def __str__(self):
        return "Guerreiro - " + super().__str__()


class Curandeiro(Personagem):
    def __init__(self, nome, vida, ataque):
        super().__init__(nome, vida, ataque)

    def atacar(self, alvo):
        dano = max(1, super().calcular_dano() - 2)
        alvo.receber_dano(dano)
        print(f"{self.nome} dá uma cajadada sem vontade em {alvo.nome}!")

    def curar(self, aliado, quantidade=10):
        aliado.receber_cura(quantidade)
        print(f"{self.nome} curou {aliado.nome}!")

    def __str__(self):
        return "Curandeiro - " + super().__str__()