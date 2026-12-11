#Feito por Nicole
from personagens import Personagem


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
            