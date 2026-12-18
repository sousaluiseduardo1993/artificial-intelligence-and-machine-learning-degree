import os
import platform


def limpar_terminal():
    comando = "cls" if platform.system() == "Windows" else "clear"
    os.system(comando)


def aguardar():
    input("\nPressione ENTER para continuar...")


# EXERCICIO 01
limpar_terminal()
print("--- Exercicio 01 ---")

palavra = input("Digite uma palavra: ")

if palavra.isupper():
    print("A palavra está toda em maiúsculas.")
else:
    print("A palavra não está toda em maiúsculas.")

aguardar()


# EXERCICIO 02
limpar_terminal()
print("--- Exercicio 02 ---")

texto = input("Digite um texto: ")
texto_maiusculo = texto.upper()
quantidade = texto_maiusculo.count("A")

print("\nTexto em maiúsculas:", texto_maiusculo)
print(f"Quantidade de A: {quantidade}")

aguardar()


# EXERCICIO 03
limpar_terminal()
print("--- Exercicio 03 ---")

palavra = input("Digite uma palavra: ")

if palavra.islower():
    print("A palavra está toda em minúsculas.")
else:
    print("A palavra contém letras maiúsculas ou não está toda em minúsculas.")

aguardar()


# EXERCICIO 04
limpar_terminal()
print("--- Exercicio 04 ---")

nome = input("Digite seu nome: ").strip()

print("Nome digitado:", nome)

aguardar()


# EXERCICIO 05
limpar_terminal()
print("--- Exercicio 05 ---")

frase = "Eu estudo Java"
frase = frase.replace("Java", "Python")

print(frase)

aguardar()


# EXERCICIO 06
limpar_terminal()
print("--- Exercicio 06 ---")

dia = 17
mes = 10
ano = 2026

print(dia, mes, ano, sep="/")

aguardar()


# EXERCICIO 07
limpar_terminal()
print("--- Exercicio 07 ---")

texto = "Olá Mundo!"
quantidade = texto.lower().count("o")

print(texto)
print(f"Quantidade de letras o: {quantidade}")

aguardar()


# EXERCICIO 08
limpar_terminal()
print("--- Exercicio 08 ---")

lista = ["Python", "SQL", "Power BI"]
frase = ", ".join(lista)

print(frase)

aguardar()


# EXERCICIO 09
limpar_terminal()
print("--- Exercicio 09 ---")

nome = "Ana Cardoso de Souza"
lista_nome = nome.split()
print(lista_nome)

aguardar()


# EXERCICIO 10
limpar_terminal()
print("--- Exercicio 10 ---")

texto = "Olá, Mundo!"
print(f"Tamanho: {len(texto)}")
print(type(texto))

aguardar()


# EXERCICIO 11
limpar_terminal()
print("--- Exercicio 11 ---")

numero = int(input("Digite um número: "))

if numero > 0 and numero % 2 != 0:
    print(f"{numero} é positivo e ímpar.")
elif numero > 0 and numero % 2 == 0:
    print(f"{numero} é positivo, mas par.")
elif numero < 0:
    print(f"{numero} é negativo.")
else:
    print(f"{numero} é zero.")

aguardar()


# EXERCICIO 12
limpar_terminal()
print("--- Exercicio 12 ---")

notas = [8.5, 7.3, 9.1]
media = sum(notas) / len(notas)
print(f"Média: {media:.2f}")

aguardar()


#EXERCICIO 13
limpar_terminal()
print("--- Exercicio 13 ---")

frase = "pYTHON É FÁCIL"
print(frase.capitalize())

aguardar()


#EXERCICIO 14
limpar_terminal()
print("--- Exercicio 14 ---")

texto = "   Olá, Mundo!   "
resultado = texto.strip().upper().replace("MUNDO", "PLANETA")
print(resultado)

aguardar()


#EXERCICIO 15
limpar_terminal()
print("--- Exercicio 15 ---")

nome = "Ana"
curso = "ADS"
semestre = 2
print(f"{nome} estuda {curso} e está no {semestre}º semestre.")

aguardar()


print("Todos os exercícios foram concluídos.")

