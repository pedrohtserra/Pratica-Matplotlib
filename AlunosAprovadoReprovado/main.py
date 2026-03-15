import matplotlib.pyplot as plt
import numpy as np

class Aluno:
    def __init__(self, nome = "", nota = 0.0):
        self.nome = nome
        self.nota = nota

print("Digite o numero de alunos: ", end="")

n = int(input())

alunos = []

aluno = Aluno()

print()

for i in range(n):
    i += 1
    print("Digite o nome do(a) aluno(a)", i, ": ", end="")
    nomeinp = input()

    print("Digite a nota do aluno", i, ": ", end="")
    notainp = float(input())
    print()

    alunos.append(Aluno(nome=nomeinp, nota=notainp))

aprovado = 0
reprovado = 0

for aluno in alunos:
    if aluno.nota >= 7.0:
        aprovado += 1
    else:
        reprovado += 1

x = np.array(["Aprovado", "Reprovado"])
y = np.array([aprovado, reprovado])

plt.bar(x, y, color=["green", "red"])
plt.yticks(range(0, n + 1))
plt.show()