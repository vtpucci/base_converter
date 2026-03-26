#Valida se a base escolhida é suportada
def validar_base(base):
    bases_validas = [2, 5, 8, 10, 16]
    return base in bases_validas

# Valida se o número inputado é válido para a base escolhida
def validar_numero(numero, base):
    caracteres_validos = "0123456789ABCDEF"

    for c in numero.upper():
        if c not in caracteres_validos[:base]:
            return False
    return True

# Converte caractere para valor numérico
def char_para_valor(c):
    if '0' <= c <= '9':
        return ord(c) - ord('0')
    else:
        return ord(c.upper()) - ord('A') + 10


# Converte valor numérico para caractere
def valor_para_char(v):
    if v < 10:
        return str(v)
    else:
        return chr(v - 10 + ord('A'))


# Converte qualquer base para decimal
def base_para_decimal(numero, base):
    decimal = 0
    potencia = 0

    for digito in reversed(numero):
        valor = char_para_valor(digito)
        decimal += valor * (base ** potencia)
        potencia += 1

    return decimal


# Converte decimal para qualquer base
def decimal_para_base(numero, base):
    if numero == 0:
        return "0"

    resultado = ""

    while numero > 0:
        resto = numero % base
        resultado = valor_para_char(resto) + resultado
        numero = numero // base

    return resultado


# Função principal de conversão
def converter(numero, base_origem, base_destino):

    decimal = base_para_decimal(numero, base_origem)

    resultado = decimal_para_base(decimal, base_destino)

    return resultado


# Menu principal
def main():
    print("Conversor de Bases Numéricas")
    print("Bases suportadas: 2, 5, 8, 10, 16")

    # Escolher base de origem primeiro
    def ler_base(mensagem):
    while True:
        try:
            base = int(input(mensagem))

            if validar_base(base):
                return base
            else:
                print("❌ Base inválida! Use apenas 2, 5, 8, 10 ou 16.")

        except:
            print("❌ Digite um número inteiro.")

    # Pedir o número
    numero = input(f"Digite o número na base {base_origem}: ")

    if not validar_numero(numero, base_origem):
        print("Erro: Número inválido para essa base.")
        return

    # Base de destino
    try:
        base_destino = int(input("Base de destino: "))
    except:
        print("Erro: Digite um número inteiro.")
        return

    if not validar_base(base_destino):
        print("Erro: Base inválida!")
        return

    resultado = converter(numero, base_origem, base_destino)

    print("Resultado:", resultado)


main()