#Feito por Lucas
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
    print("--- MENU DA GUILDA ---")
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