class Pedido:
    def __init__(self, Cliente, produtos = None):
        self.cliente = Cliente
        self.produtos = produtos if produtos else []
    
    def valor_total(self):
        return sum(produto.preco for produto in self.produtos)

    def __str__(self):
        return f"Pedido de {self.cliente.nome} - Total: R${self.valor_total():.2f}"