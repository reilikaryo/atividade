class Cliente:
    def __init__(self, nome, telefone, pedido = None):
        if not nome or not telefone:
            raise ValueError("Nome e telefone não podem ser nulos")
        self.nome = nome
        self.telefone = telefone
        self.pedido = pedido or []
    def editar(self, nome, telefone, pedido):
        if not nome or not telefone or pedido is None:
            return 'Nenhum dos campos podem ser nulos'
        self.nome = nome
        self.telefone = telefone
        self.pedido = pedido
        return 'Dados atualizados com sucesso'

    def __str__(self):
        pedidos_str = ", ".join(str(pedido) for pedido in self.pedido) if self.pedido else "Nenhum pedido"
        return f"{self.nome} ({self.telefone}) - Pedidos: {pedidos_str}"