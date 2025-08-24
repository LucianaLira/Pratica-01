# Lendo os números do usuário
numeroA = int(input("Digite o valor de A: "))
numeroB = int(input("Digite o valor de B: "))
numeroC = int(input("Digite o valor de C: "))
numeroD = int(input("Digite o valor de D: "))


#Cálculo da diferença dos produtos 
diferenca = (numeroA * numeroB - numeroC * numeroD)

#Resultados

print("A fórmula para a diferença é: A * B - C * D")
print(f"Substituindo os valores fornecidos: ({numeroA} * {numeroB} - {numeroC * numeroD})")
print(f"O resultado da difereça é DIFERENCA = {diferenca}")

print("O valor da variável é", diferenca)
