class Cliente:
    def __init__(self, nome, telefone, pedido):
        self.nome = nome
        self.telefone = telefone
        self.pedido = pedido
    def editar(self, nome, telefone, pedido):
        if nome == '' or telefone == '' or pedido == '':
            return 'Nenhum dos campos podem ser nulos'
        self.nome = nome
        self.telefone = telefone
        self.pedido = pedido
    def cadastrar(self, nome, telefone):
        if nome == '' or telefone == '':
            return 'O campo nome ou telefone nao podem ser nulos'
        self.nome = nome
        self.telefone = telefone
    def remover(self, telefone):
        if telefone == self.telefone:
            self.telefone = ''
