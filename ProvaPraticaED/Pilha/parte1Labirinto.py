import random
from Pilha import Pilha

PAREDE = "#"
LIVRE = " "
BECO = "x"
VISITADA = "."
def labirinto(n = 15):
    labi = [[PAREDE for i in range(n)] for i in range(n)]
    for i in range(1, n - 1):
        for j in range(1, n - 1):
           if random.randint(0, 2) == 0:
               labi[i][j] = PAREDE
           else:
               labi[i][j] = LIVRE
               
    labi[1][1] = LIVRE
    labi[n - 2][n - 1] = LIVRE

    return labi
def tela(x, y, labi):
    for i in range(len(labi)):
        for j in range(len(labi)):
            if i == x and j == y:
                print("R", end="")
            else:
                print(labi[i][j], end="")
        print()
    print()

def saida(labi):
    pilha = Pilha()
    tamanho = len(labi)
    i, j = 1, 1

    tela(i, j, labi)

    while not (i == tamanho - 2 and j == tamanho - 1):
        labi[i][j] = VISITADA

        if labi[i][j + 1] == LIVRE:
            pilha.empilhar((i, j))
            j = j + 1
        elif labi[i + 1][j] == LIVRE:
            pilha.empilhar((i, j))
            j = j - 1
        elif labi[i][j - 1] == LIVRE:
            pilha.empilhar((i, j))
            j = j - 1
        elif labi[i - 1][j] == LIVRE:
            pilha.empilhar((i, j))
            i = i - 1
        else:
            if pilha.vazia():
                return False

            labi[i][j] = BECO
            i, j = pilha.desempilhar()

        tela(i, j, labi)
    return True

if __name__ == "__main__":
    lab = labirinto(15)
    achou = saida(lab)

    if achou:
        print("O rato saiu")
    else:
        print("Sem saída")