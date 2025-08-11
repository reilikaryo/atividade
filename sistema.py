from cliente import Cliente
from pedido import Pedido

class Sistema:
    def __init__(self):
        self.clientes = []
        self.produtos = {}
        self.pedidos = []

    def cadastrar_clientes(self):
        nome = input("Nome do cliente: ").strip()
        telefone = input("Telefone do cliente: ").strip()
        if not nome or not telefone:
            print("Nome e telefone são obrigatórios")
            return
        try:
            cliente = Cliente(nome, telefone)
        except ValueError as e:
            print(e)
            return
        self.clientes.append(cliente)
        print("Cliente cadastrado com sucesso!")
    
    def buscar_cliente(self):
        termo = input("Digite o nome (ou parte do nome) do cliente\n").lower()
        encontrados = [c for c in self.clientes if termo in c.nome.lower()]
        if encontrados:
            for i, c in enumerate(encontrados, 1):
                print(f"{i} - {str(c)}")
        else:
            print("Cliente não encontrado")
    
    def adicionar_pedido(self):
        if not self.clientes:
            print("Não há clientes cadastrados")
            return
        if not self.produtos:
            print("Não há produtos cadastrados.")
            return
    
        print("\nClientes:")
        for i, c in enumerate(self.clientes, 1):
            print(f"{i} - {c.nome} ({c.telefone})")
        escolha = input("Escolha o cliente pelo número: ").strip()
        if not escolha.isdigit():
            print("Escolha inválida")
            return
        idx = int(escolha) - 1
        if not (0 <= idx < len(self.clientes)):
            print("Cliente inválido")
            return
        cliente = self.clientes[idx]

        pedido = Pedido(cliente)
        produtos_list = list(self.produtos.items())

        while True:
            print("\nProdutos disponíveis:")
            for i, (nome, preco) in enumerate(produtos_list, 1):
                print(f"{i} - {nome} (R${preco:.2f})")
            
            escolha = input("Escolha o produto pelo número (ou 'fim' para encerrar): ").strip()
            if escolha.lower() == "fim":
                break
            if not escolha.isdigit():
                print("Escolha inválida")
                continue
            pidx = int(escolha) - 1
            if not (0 <= pidx < len(produtos_list)):
                print("Produto inválido")
                continue
            
            produto_nome, produto_preco = produtos_list[idx]
            pedido.produtos.append((produto_nome, produto_preco))
            print(f"Produto '{produto_nome}' adicionado ao pedido")

        if not pedido.produtos:
            print("Pedido cancelado (nenhum produto selecionado)")
            return
        
        cliente.pedido.append(pedido)
        self.pedidos.append(pedido)
        print("Pedido registrado com sucesso!")

    def adicionar_produto(self):
        nome = input("Nome do produto: ").strip()
        if not nome:
            print("Nome inválido")
            return
        preco_raw = input("Preço do produto: ").strip()
        try:
            preco = float(preco_raw)
            self.produtos[nome] = preco
            print("Produto cadastrado com sucesso!")
        except ValueError:
            print("Preço inválido. Use um número real positivo")
    
    def editar_produto(self):
        if not self.produtos:
            print("Nenhum produto cadastrado")
            return

        produtos_list = list(self.produtos.items())
        print("\nProdutos:")
        for i, (nome, preco) in enumerate(produtos_list, 1):
            print(f"{i} - {nome} (R${preco:.2f})")
        
        escolha = input("Escolha o produto pelo número: ").strip()
        if not escolha.isdigit():
            print("Escolha uma opção válida!")
            return
        idx = int(escolha) - 1
        if not (0 <= idx < len(produtos_list)):
            print("Produto inválido")
            return
        
        nome_atual, preco_atual = produtos_list[idx]
        novo_nome = input(f"Novo nome ({nome_atual}) (Enter para manter): ").strip() or nome_atual
        novo_preco_str = input(f"Novo preço (R${preco_atual:.2f}) (Enter para manter): ").strip()
        try:
            novo_preco = float(novo_preco_str) if novo_preco_str else preco_atual
        except ValueError:
            print("Print inválido")
            return
        
        if novo_nome != nome_atual:
            self.produtos.pop(nome_atual, None)
        self.produtos[novo_nome] = novo_preco
        print("Produto atualizado com sucesso")

    def remover_cliente(self):
        if not self.clientes:
            print("Nenhum cliente cadastrado")
            return
        escolha = input("Escolha o cliente pelo número para remover: ").strip()
        if not escolha.isdigit():
            print("Opção inválida")
            return
        idx = int(escolha) - 1
        if 0 <= idx < len(self.clientes):
            removed = self.clientes.pop(idx)
            self.pedidos = [p for p in self.pedidos if p.cliente is not removed]
            print(f"Cliente '{removed.nome}' removido")
        else:
            print("Cliente inválido")

    def remover_produto(self):
        if not self.produtos:
            print("Nenhum produto cadastrado")
            return
        produtos_list = list(self.produtos.items())
        escolha = input("Escolha o produto pelo número para remover: ").strip()
        if not escolha.isdigit():
            print("Opção inválida")
            return
        idx = int(escolha) - 1
        if 0 <= idx < len(produtos_list):
            nome_remover = produtos_list[idx][0]
            self.produtos.pop(nome_remover, None)
            print(f"Produto '{nome_remover}' removido")
        else:
            print("Produto inválido")
    
    def remover_pedido(self):
        if not self.pedidos:
            print("Nenhum pedido registrado")
            return
        escolha = input("Escolhe o pedido pelo número para remover: ").strip()
        if not escolha.isdigit():
            print("Opção inválida")
            return
        idx = int(escolha) - 1
        if 0 <= idx < len(self.pedidos):
            pedido = self.pedidos.pop(idx)
            print("Pedido removido")
        else:
            print("Pedido inválido")
