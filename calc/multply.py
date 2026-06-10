from operations import Operator

data = [
    "0 ZER A 3 1",
    "1 SUB A 2",
    "2 ADD D 0",
    "3 ZER D 12 4",
    "4 SUB D 5",
    "5 ZER B 9 6",
    "6 SUB B 7",
    "7 ADD A 8",
    "8 ADD C 5",
    "9 ZER C 3 10",
    "10 SUB C 11",
    "11 ADD B 9",
]

inputs = ["5,3", "2,4", "5,9", "0,0", "100,100"]
expect = [15, 8, 45, 0, 10000]

Operator.show_result(data, "A", inputs, expect)


# ====================== EXPLICAÇÃO ======================
#   O código acima é uma operação de multiplicação,
#   o input separado por virgula tem 2 numeros.
#   o primeiro vira a var A e o segundo a var B.
#   o resultado da multiplicação fica na var A, B tem seu valor restaurado,
#   C e D ficam zerados.

#   "0 ZER A 3 1",
#   Verificamos se A é zero, se for, pulamos para 3, se não, fazemos 1
#
#   "1 SUB A 2",
#   Subtraímos 1 de A e pulamos para 2
#
#   "2 ADD D 0",
#   Adicionamos 1 a D e pulamos para 0.
#   Ficamos nesse loop até o valor de A ser passado para D
#
#   "3 ZER D 12 4",
#   Verificamos se D é Zero, se for, pulamos para 12 (fim) se não, vamos para 4
#
#   "4 SUB D 5",
#   Subtraimos 1 de D e pulamos para 5
#
#   "5 ZER B 9 6",
#   Verificamos se B é zero, se for, pulamos para 9, se não, vamos para 6
#
#   "6 SUB B 7",
#   Subtraimos 1 de B e pulamos para 7
#
#   "7 ADD A 8",
#   Adicionamos 1 a A e pulamos para 8
#
#   "8 ADD C 5",
#   Adicionamos 1 a C e pulamos para 5
#
#   "9 ZER C 3 10",
#   Verificamos se C é zero, se for, pulamos para 3, se não, vamos para 10
#
#   "10 SUB C 11",
#   Subtraimos 1 de C e pulamos para 11
#
#   "11 ADD B 9",
#   Adicionamos 1 a B e voltamos para 9
