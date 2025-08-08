# import pandas as pd

# classe principal do sistema
class Main:
    #classe que executará as funções principais
    def __init__(opcao):
        while True:
            opcao = int(input("Selecione o que deseja:\n"
            "1 - Cadastrar um novo cliente\n"
            "2 - Buscar cliente\n"
            "3 - Adicionar pedidos a Clientes\n"
            "4 - Adicionar produtos\n"
            "5 - Editar produtos\n"
            "6 - Remover clientes\n"
            "7 - Remover produtos\n"
            "8 - Remover pedido\n"
            "9 - Sair do programa\n"))
            match opcao:
                case 1:
                    # Cadastro
                    pass
                case 2:
                    # Buscar cliente
                    pass
                case 3:
                    # Adicionar pedidos
                    pass
                case 4:
                    # Adicionar produtos
                    pass
                case 5:
                    # Editar produtos
                    pass
                case 6:
                    # Remover cliente
                    pass
                case 7:
                    # Remover produto
                    pass
                case 8:
                    # Remover pedido
                    pass
                case 9:
                    print('Programa finalizado!')
                case _:
                    print("Selecione uma opção válida!")
                
            if opcao == 9:
                break




# chamando a classe main
Main()
# cadastro de cliente ( nome, pedido -> 'produto', número )
# criação de cardápio ( preço, nome )
# fidelização