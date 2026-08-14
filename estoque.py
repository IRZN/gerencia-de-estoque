class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
    
    def valor_total_estoque(self):
        return self.preco * self.estoque
    
    def retirar_estoque(self, qtd):
        if self.estoque >= qtd:
            self.estoque -= qtd
        else:
            return "Estoque Insuficiente"
    
class Item:
    def __init__(self, produto, quantidade):
        self.produto = produto
        self.quantidade = quantidade
    
    def subtotal(self):
        return self.produto.preco * self.quantidade
    
class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.itens = []
        self.status = "Aberto"

    def adicionar_item(self, produto, quantidade):
        if self.status != "Aberto":
            return "Pedido Fechado"
        
        self.itens.append(Item(produto, quantidade))

    def calcular_total(self):
        total = 0
        for item in self.itens:
            total += item.subtotal()
        return total
    
    def finalizar(self):
        for item in self.itens:
            if item.produto.estoque < item.quantidade:
                return "Estoque Insuficiente"
        for item in self.itens:
            item.produto.retirar_estoque(item.quantidade)
        self.status = "Fechado"

    def exibir_resumo(self):
        print(f'Pedido de {self.cliente}')
        for item in self.itens:
            print(f'{item.produto.nome} x{item.quantidade} = R${item.subtotal()}')
        print(f'Total: R${self.calcular_total()}')
        print(f'Status: {self.status}')

p1 = Produto("mouse", 50, 10)
p2 = Produto("teclado", 100, 5)
p3 = Produto("fone", 80, 3)

pedido1 = Pedido("João")
pedido1.adicionar_item(p1, 2)
pedido1.adicionar_item(p2, 1)

pedido1.finalizar()
pedido1.exibir_resumo()