num1 = int(input("Digite o primeiro número inteiro: "))
num2 = int(input("DIgite o segundo número inteiro: "))

if num2 <= num1:
    print("O segundo inteiro deve ser maior que o primeiro")
    int(input(print("Digite novamente o segundo inteiro")))
else:
    soma = sum(range(num1, num2 + 1))

print(f"A soma dos inteiros apresentados será: {soma}")

temp = [23.6, 37.9, 25.1, 19.0, 29.8]

lista_temp = [23.6, 37.9, 25.1, 19.0, 29.8]

menor_temp = lista_temp[0]
for cel in lista_temp:
    if cel < menor_temp:
        menor_temp = cel

maior_temp = lista_temp[0]
for cel in lista_temp:
    if cel > maior_temp:
        maior_temp = cel

med_arit = sum(lista_temp) / len(lista_temp)

print(f"A menor temperatura da lista é: {menor_temp}")
print(f"A maior temperatura da lista é: {maior_temp}")
print(f"A média aritmética da lista de temperatura é: {round(med_arit, 2)}")

def arredondar_notas(notas):
    arredondadas = []
    for nota in notas:
        if nota < 38:
            arredondadas.append(nota)
        else:
            resto = nota % 5
            if resto >= 3:
                arredondadas.append(nota + (5 - resto))
            else:
                arredondadas.append(nota)
    return arredondadas

print(arredondar_notas([73, 67, 38, 33]))