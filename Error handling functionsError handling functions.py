

# raise - lançando exceções (erros)

# aqui ele checa se sua divisao 'd' é um numero que nao possibita divisão
def nao_aceito_zero(d):
    if d == 0:
        raise ZeroDivisionError('Voce esta tentando dividir por 0')
    return True


# aqui ele checa se o numero n e o d é int ou float
def deve_ser_int_ou_float(n):
    if not isinstance(n, (float, int)):
        raise TypeError(f'{n} deve ser int ou float')

"""
aqui é minha divisão o calculo em si, primeiro ele lança as funções de checagem
para saber se meu calculo de divisão n / d são float ou int, logo após ele passa 
a funçao de checagem se o numero é ZERO, pois nao tem como fazer uma divisao por 0
"""

def divide (n, d):
    deve_ser_int_ou_float(n)
    deve_ser_int_ou_float(d)
    nao_aceito_zero(d)
    return n / d
    

print(divide(8, 0))