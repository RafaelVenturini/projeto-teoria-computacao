from operations import Operator

data = [
    "0 ZER A 3 1",
    "1 SUB A 2",
    "2 ADD C 0",
    "3 ZER B 6 4",
    "4 SUB B 5",
    "5 ADD C 3",
]

inputs = ["5,3", "2,4", "5,9", "0,0", "100,100"]

for input in inputs:
    operator = Operator(data, input)
    operator.execute(data)
    print(f"Input: {input} -> Output: {operator.memory['C']}")


# ====================== EXPLICAÇÃO ======================
# O código acima é uma operação de soma,
# o input separado por virgula tem 2 numeros.
# o primeiro vira a var A e o segundo a var B.
# o resultado da soma fica na var C.

#    "0 ZER A 3 1",
#    Checamos se A é zero, se for, pulamos para 3, se não, fazemos 1"
#
#    "1 SUB A 2",
#    Subtraímos 1 de A e pulamos para 2
#
#    "2 ADD C 0",
#    Adicionamos 1 a C e pulamos para 0.
#    Ficamos nesse loop até o valor de A ser passado para C.
#
#    "3 ZER B 6 4",
#    Checamos se B é zero, se for, pulamos para 6 (fim), se não, fazemos 4
#
#    "4 SUB B 5",
#    Subtraímos 1 de B e pulamos para 5
#
#    "5 ADD C 3",
#    Adicionamos 1 a C e pulamos para 3.
#    Ficamos nesse loop até o valor de B ser passado para C.
#
#    com isso zeramos A e B, C retorna a soma
