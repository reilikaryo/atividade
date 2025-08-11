from sistema import Sistema

# classe principal do sistema
class Main:
    #classe que executará as funções principais
    def __init__(opcao):
        sistema = Sistema()
        while True:
            try:
                opcao = int(input("Selecione o que deseja:\n"
                "1 - Cadastrar um novo cliente\n"
                "2 - Buscar cliente\n"
                "3 - Adicionar pedidos a Clientes\n"
                "4 - Adicionar produtos\n"
                "5 - Editar produtos\n"
                "6 - Remover clientes\n"
                "7 - Remover produtos\n"
                "8 - Remover pedido\n"
                "9 - Sair do programa\n"
                ).strip())
            except ValueError:
                print("Digite um número válido")
                continue

            match opcao:
                case 1:
                    sistema.cadastrar_clientes()
                case 2:
                    sistema.buscar_cliente()
                case 3:
                    sistema.adicionar_pedido()
                case 4:
                    sistema.adicionar_produto()
                case 5:
                    sistema.editar_produto()
                case 6:
                    sistema.remover_cliente()
                case 7:
                    sistema.remover_produto()
                case 8:
                    sistema.remover_pedido()
                case 9:
                    print('Programa finalizado!')
                    break
                case _:
                    print("Selecione uma opção válida!")



# chamando a classe main
Main()
# cadastro de cliente ( nome, pedido -> 'produto', número )
# criação de cardápio ( preço, nome )
# fidelização