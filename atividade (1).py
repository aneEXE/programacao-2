m = []

for i in range(3):
    linha = []
    for j in range(3):
        x = int(input(f"Digite o valor da linha {i} e coluna {j}: "))
        linha.append(x)
    m.append(linha)


print("\nMatriz:")
for linha in m:
    print(linha)


i = int(input("\nDigite a linha para buscar (0 a 2): "))
j = int(input("Digite a coluna para buscar (0 a 2): "))
print("Valor encontrado:", m[i][j])


i = int(input("\nDigite a linha para alterar (0 a 2): "))
j = int(input("Digite a coluna para alterar (0 a 2): "))
x = int(input("Digite o novo valor: "))
m[i][j] = x

print("\nMatriz após alteração:")
for linha in m:
    print(linha)


i = int(input("\nDigite a linha para deletar (0 a 2): "))
j = int(input("Digite a coluna para deletar (0 a 2): "))
m[i][j] = None

print("\nMatriz após deletar:")
for linha in m:
    print(linha)


soma_principal = 0
for i in range(3):
    if m[i][i] is not None:
        soma_principal += m[i][i]


soma_secundaria = 0
for i in range(3):
    if m[i][2 - i] is not None:
        soma_secundaria += m[i][2 - i]

print("\nSoma da diagonal principal:", soma_principal)
print("Soma da diagonal secundária:", soma_secundaria)