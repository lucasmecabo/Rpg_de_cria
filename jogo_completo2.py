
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


class Guilda:
    def __init__(self, nome, limite=4):
        self.nome = nome
        self.limite = limite
        self._membros = []

    def adicionar(self, personagem):
        if len(self._membros) < self.limite:
            self._membros.append(personagem)
            return True
        return False

    def get_membros(self):
        return self._membros

    def vivos(self):
        return [membro for membro in self._membros
                if membro.esta_vivo()]

    def quantos_vivos(self):
        return len(self.vivos())

    def quantos(self):
        return self.quantos_vivos()

    def vida_total(self):
        total = 0
        for membro in self._membros:
            total += membro.get_vida()
        return total

    def relatorio(self):
        print("=== Guilda:", self.nome, "===")
        for membro in self._membros:
            print(membro)

    def atacar_todos(self, alvo):
        for membro in self._membros:
            if membro.esta_vivo() and alvo.esta_vivo():
                membro.atacar(alvo)

    def curar_todos(self, pontos):
        for membro in self._membros:
            if membro.esta_vivo() and isinstance(membro, Curandeiro):
                for aliado in self._membros:
                    if aliado.esta_vivo():
                        membro.curar(aliado, pontos)

    def foi_derrotada(self):
        return self.quantos_vivos() == 0


class Inimigo(Personagem):
    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida, forca)

    def atacar_guilda(self, guilda):
        mais_ferido = None

        for membro in guilda.get_membros():
            if membro.esta_vivo():
                if (mais_ferido is None or
                        membro.get_vida() < mais_ferido.get_vida()):
                    mais_ferido = membro

        if mais_ferido is not None:
            print(self.nome, "contra-ataca o mais ferido!")
            self.atacar(mais_ferido)


def criar_guilda():
    guilda = Guilda("Lobos de Prata", 3)

    mago = Mago("Kael", 80, 15)
    guerreiro = Guerreiro("Thorn", 120, 12)
    curandeiro = Curandeiro("Mira", 90, 8)

    guilda.adicionar(mago)
    guilda.adicionar(guerreiro)
    guilda.adicionar(curandeiro)

    inimigo = Inimigo("Goblin Rei", 150, 10)

    return guilda, inimigo


def mostrar_menu():
    print("\n--- MENU DA GUILDA ---")
    print("1 - Ver a guilda")
    print("2 - Atacar o inimigo")
    print("3 - Curar a guilda")
    print("4 - Ver o placar")
    print("0 - Sair")


def main():
    guilda, inimigo = criar_guilda()

    print("A guilda Lobos de Prata enfrenta o Goblin Rei!")

    while True:
        mostrar_menu()
        escolha = input("Escolha: ")

        if escolha == "1":
            guilda.relatorio()

        elif escolha == "2":
            if inimigo.esta_vivo():
                guilda.atacar_todos(inimigo)

                if inimigo.esta_vivo():
                    inimigo.atacar_guilda(guilda)

            else:
                print("O inimigo já foi derrotado!")

        elif escolha == "3":
            guilda.curar_todos(10)
            print("A guilda recuperou 10 pontos de vida!")

            if inimigo.esta_vivo():
                inimigo.atacar_guilda(guilda)

        elif escolha == "4":
            print("--- PLACAR ---")
            print("Vida do inimigo:", inimigo.get_vida())
            print("Vida da guilda:", guilda.vida_total())
            print("Personagens vivos:", guilda.quantos_vivos())

        elif escolha == "0":
            print("Você saiu do jogo!")
            break

        else:
            print("Opção inválida!")

        if not inimigo.esta_vivo():
            print("VITÓRIA! O Goblin Rei foi derrotado!")
            break

        if guilda.foi_derrotada():
            print("DERROTA! A guilda foi derrotada!")
            break


if __name__ == "__main__":
    main()
