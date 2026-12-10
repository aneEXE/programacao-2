estoque = {
    "lapis": 10,
    "caderno": 5,
    "borracha": 8
}

estoque["caneta"] = 12
estoque["lapis"] = 15

produto = input("Digite o nome do produto: ")

if produto in estoque:
    print("Produto encontrado!")
    print("Quantidade:", estoque[produto])
else:
    print("Produto não existe no estoque.")

quantidade_removida = estoque.pop("borracha")
print("Quantidade de borrachas removidas:", quantidade_removida)

print("\nEstoque atualizado:")

for produto, quantidade in estoque.items():
    print(f"{produto}: {quantidade}")

total = sum(estoque.values())
print("Total de produtos no estoque:", total)