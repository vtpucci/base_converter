# ============================================
# CONVERSOR DE BASES NUMÉRICAS
# Suporta: 2, 5, 8, 10, 16
# ============================================

# -------------------------------
# Biliotecas
# -------------------------------

import os # para limpar a tela

# -------------------------------
# Converte caractere → valor numérico
# Ex: 'A' → 10
# -------------------------------
def char_para_valor(c):
    if '0' <= c <= '9':
        return ord(c) - ord('0')
    else:
        return ord(c.upper()) - ord('A') + 10


# -------------------------------
# Converte valor numérico → caractere
# Ex: 10 → 'A'
# -------------------------------
def valor_para_char(v):
    if v < 10:
        return str(v)
    else:
        return chr(v - 10 + ord('A'))


# -------------------------------
# Converte de qualquer base para decimal
# -------------------------------
def base_para_decimal(numero, base):
    decimal = 0
    potencia = 0

    # percorre da direita para esquerda
    for digito in reversed(numero):
        valor = char_para_valor(digito)
        decimal += valor * (base ** potencia)
        potencia += 1

    return decimal


# -------------------------------
# Converte de decimal para qualquer base
# -------------------------------
def decimal_para_base(numero, base):
    if numero == 0:
        return "0"

    resultado = ""

    while numero > 0:
        resto = numero % base
        resultado = valor_para_char(resto) + resultado
        numero = numero // base

    return resultado


# -------------------------------
# Função principal de conversão
# -------------------------------
def converter(numero, base_origem, base_destino):
    decimal = base_para_decimal(numero, base_origem)
    return decimal_para_base(decimal, base_destino)


# -------------------------------
# Valida se a base é permitida
# -------------------------------
def validar_base(base):
    return base in [2, 5, 8, 10, 16]


# -------------------------------
# Valida se o número é válido para a base
# -------------------------------
def validar_numero(numero, base):
    caracteres_validos = "0123456789ABCDEF"
    numero = numero.upper()

    for c in numero:
        if c not in caracteres_validos[:base]:
            return False

    return True


# -------------------------------
# Lê base válida (repete até acertar)
# -------------------------------
def ler_base(mensagem):
    while True:
        try:
            base = int(input(mensagem))

            if validar_base(base):
                return base
            else:
                print("Base inválida! Use apenas 2, 5, 8, 10 ou 16.")

        except:
            print("Digite um número inteiro.")


# -------------------------------
# Lê número válido (repete até acertar)
# -------------------------------
def ler_numero(base):
    while True:
        numero = input(f"Digite o número na base {base}: ")

        if validar_numero(numero, base):
            return numero
        else:
            print("Número inválido para essa base. Tente novamente.")


# -------------------------------
# Programa principal
# -------------------------------

# Limpar a tela entes de rodar
os.system('cls')

def main():
    print("===================================")
    print("  CONVERSOR DE BASES NUMÉRICAS")
    print("===================================")
    print("Bases suportadas: 2, 5, 8, 10, 16\n")

    while True:
        # 1. Escolher base de origem
        base_origem = ler_base("Base de origem: ")

        # 2. Digitar número
        numero = ler_numero(base_origem)

        # 3. Escolher base de destino
        base_destino = ler_base("Base de destino: ")

        # 4. Converter
        resultado = converter(numero, base_origem, base_destino)

        # 5. Mostrar resultado
        print(f"\n Resultado: {resultado}\n")

        # 6. Perguntar se deseja continuar
        continuar = input("Deseja fazer outra conversão? (s/n): ").lower()

        # Limpar a tela para a próxima conversão
        if continuar == 's':
            os.system('cls ')
        
        # Encerrar
        if continuar != 's':
            print("\nEncerrando o programa...")
            break


# Executa o programa
main()