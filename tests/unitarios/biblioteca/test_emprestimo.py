# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_dias_atraso_igual_a_zero():
    assert calcular_multa_atraso (0) == 0.0

def test_dias_atraso_negativo():
    assert calcular_multa_atraso (-1) == 0.0

def test_dias_de_atraso_igual_a_quatro():
    assert calcular_multa_atraso (1) == 1.50

def test_dias_de_atraso_igual_a_sete():
    assert calcular_multa_atraso (7) == 10.5

def test_dias_de_atraso_maior_que_sete():
    assert calcular_multa_atraso (8) == 29.0

# acrescentando test

def test_desconto_professor():
    assert calcular_multa_atraso (4, "professor") == 3.00

def test_desconto_professor_uma_maiuscula():
    assert calcular_multa_atraso (4, "Professor") == 3.00

def test_desconto_professor__tudo_maiusculo():
    assert calcular_multa_atraso (4, "PROFESSOR") == 3.00

def test_desconto_funcionario():
    assert calcular_multa_atraso (10, "funcionario") == 28.0

def test_teto_maximo():
    assert calcular_multa_atraso (25, "aluno") == 60.0