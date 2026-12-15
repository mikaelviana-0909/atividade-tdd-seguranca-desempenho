# RED:
# def calcular_total(valor):
#     pass

# GREEN:
# def calcular_total(valor):
#     if valor < 0:
#         raise ValueError("O valor não pode ser negativo")
#     if valor >= 500:
#         return round(valor * 0.80, 2)
#     if valor >= 100:
#         return round(valor * 0.90, 2)
#     return valor

#REFACTOR:
def calcular_total(valor):
    if valor < 0:
        raise ValueError("O valor não pode ser negativo")

    if valor >= 500:
        desconto = 0.20
    elif valor >= 100:
        desconto = 0.10
    else:
        desconto = 0

    return round(valor * (1 - desconto), 2)