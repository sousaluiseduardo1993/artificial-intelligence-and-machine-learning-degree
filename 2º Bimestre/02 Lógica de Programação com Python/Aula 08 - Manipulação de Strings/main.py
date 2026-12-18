nome = input("Digite seu nome: ")

print(f"Primeira letra: {nome[0]}")
print(f"Última letra: {nome[-1]}")
print(f"Três primeiras letras: {nome[:3]}")
print(f"Três últimos caracteres: {nome[-3:]}")
print(f"Nome invertido: {nome[::-1]}")
print(f"Quantidade de caracteres: {len(nome)}")