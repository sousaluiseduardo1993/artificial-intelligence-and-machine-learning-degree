# ============================================================
# EXERCÍCIOS DE PYTHON — 01 A 10
# ============================================================


# ============================================================
# EXERCÍCIO 01 — IDENTIFICAÇÃO
# Explique o que a variável do for recebe a cada repetição.
# ============================================================

print("Exercício 01")

for numero in range(1, 4):
    print("A variável recebe:", numero)


# ============================================================
# EXERCÍCIO 02 — PREVISÃO
# Qual saída produz:
# for letra in "AB": print(letra)
# ============================================================

print("\nExercício 02")

for letra in "AB":
    print(letra)


# ============================================================
# EXERCÍCIO 03 — RANGE()
# Exiba os números de 1 a 5 usando range().
# ============================================================

print("\nExercício 03")

for numero in range(1, 6):
    print(numero)


# ============================================================
# EXERCÍCIO 04 — PASSO
# Exiba os números pares de 2 a 10 com range() e passo 2.
# ============================================================

print("\nExercício 04")

for numero in range(2, 11, 2):
    print(numero)


# ============================================================
# EXERCÍCIO 05 — CORREÇÃO
# Corrija a sintaxe e a indentação:
# for i in range(3) print(i)
# ============================================================

print("\nExercício 05")

for i in range(3):
    print(i)


# ============================================================
# EXERCÍCIO 06 — ACUMULADOR
# Calcule a soma dos números de 1 a 10 usando for.
# ============================================================

print("\nExercício 06")

soma = 0

for numero in range(1, 11):
    soma = soma + numero

print("Soma dos números de 1 a 10:", soma)


# ============================================================
# EXERCÍCIO 07 — STRING
# Percorra a palavra "Python" e exiba cada caractere.
# ============================================================

print("\nExercício 07")

palavra = "Python"

for caractere in palavra:
    print(caractere)


# ============================================================
# EXERCÍCIO 08 — CONTINUE
# Percorra de 1 a 5, mas não exiba o número 3.
# ============================================================

print("\nExercício 08")

for numero in range(1, 6):

    if numero == 3:
        continue

    print(numero)


# ============================================================
# EXERCÍCIO 09 — BREAK
# Percorra de 1 a 10 e pare ao encontrar o número 4.
# ============================================================

print("\nExercício 09")

for numero in range(1, 11):

    if numero == 4:
        break

    print(numero)


# ============================================================
# EXERCÍCIO 10 — COMBINAÇÃO
# Use for, range(), continue e break para filtrar uma sequência.
# ============================================================

print("\nExercício 10")

for numero in range(1, 11):

    if numero % 2 != 0:
        continue

    if numero == 8:
        break

    print(numero)

# ============================================================
# DESAFIO TABUADA!
# ============================================================

numero = int(input("Digite um número: "))

for i in range(1, 11):
    resultado = numero * i
    print(numero, "x", i, "=", resultado)