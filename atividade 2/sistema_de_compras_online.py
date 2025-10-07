class Produto:
   
    def __init__(self, nome: str, preco_unitario: float):
        self.nome = nome
        self.preco_unitario = preco_unitario
        print(f"Produto '{self.nome}' criado.")

    def __str__(self):
        return f"{self.nome} (R$ {self.preco_unitario:.2f})"


class ItemDoCarrinho:
    
    def __init__(self, produto: Produto, quantidade: int):
        self.produto = produto
        self.quantidade = quantidade
        
    def calcular_subtotal(self) -> float:
        return self.produto.preco_unitario * self.quantidade


class CarrinhoDeCompras:
    
    def __init__(self):
        self.itens = []
        print("Carrinho de Compras criado.")

    def adicionar_item(self, produto: Produto, quantidade: int):
        
        novo_item = ItemDoCarrinho(produto, quantidade)
        self.itens.append(novo_item)
        print(f"--> Adicionado: {quantidade}x {produto.nome}")

    def calcular_total(self) -> float:
    
        total = 0.0
        for item in self.itens:
            total += item.calcular_subtotal()
        return total


print("--- 2. Criação dos Produtos ---")
p_monitor = Produto("Monitor", 850.00)
p_mouse = Produto("Mouse", 120.50)
p_teclado = Produto("Teclado", 300.00)

print("\n--- 3. Criação do Carrinho ---")
carrinho_cliente = CarrinhoDeCompras()

print("\n--- 4. Adição dos Produtos ao Carrinho ---")
carrinho_cliente.adicionar_item(p_monitor, 1)
carrinho_cliente.adicionar_item(p_mouse, 2)
carrinho_cliente.adicionar_item(p_teclado, 1)

print("\n--- 5. Cálculo e Impressão do Total ---")
total_carrinho = carrinho_cliente.calcular_total()

print("\nDetalhes do Carrinho:")
for i, item in enumerate(carrinho_cliente.itens):
    subtotal = item.calcular_subtotal()
    print(f"  {i+1}. {item.quantidade}x {item.produto.nome} -> R$ {subtotal:.2f}")

print("-" * 30)
print(f"VALOR TOTAL DO CARRINHO: R$ {total_carrinho:.2f}")

# Exemplo da Agregação: O Produto original continua existindo, mesmo que o item
# do carrinho seja removido ou o carrinho "destruído".
del carrinho_cliente
# A variável p_monitor ainda existe e pode ser usada.
print(f"\n[DEMO AGREGAÇÃO] O Produto original ainda existe: {p_monitor}")