LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00
TETO_MAXIMO_MULTA = 60.0


def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:

    if dias_atraso <= 0:
     return 0.0

    elif dias_atraso <= LIMITE_ATRASO_LEVE:
       valor = dias_atraso * VALOR_DIARIA_LEVE 

    else: 
       valor = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE



    perfil_leitor = perfil_leitor.lower()

    if perfil_leitor == "professor":
       valor = valor * 0.5
    elif perfil_leitor == "funcionario":
       valor = valor * 0.8

    if valor > TETO_MAXIMO_MULTA:
       valor = TETO_MAXIMO_MULTA
    return valor
