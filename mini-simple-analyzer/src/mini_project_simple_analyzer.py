# receber lista de numeros
numeros = [10, 7, 8, 6, 9]

soma = 0
quantidade = 0

# usar for
for numero in numeros:
    soma = soma + numero
    quantidade +=1

# calcular media
media = soma / quantidade

#if e else
if media >= 7:
    resultado = "aprovado"
else:
    resultado = "Reprovado"

#imprimir resultado formatado
print("------RESULTADO------")
print(f"Números:{numeros}")
print(f"Média: {media:.2f}")
print(f"Situação: {resultado}")
