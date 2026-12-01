from parte1Labirinto import labirinto, PAREDE, LIVRE, saida

def testando_labiritno():
    tamanho = 10
    lab = labirinto(tamanho)

    assert len(lab) == tamanho
    assert len(lab[0]) == tamanho
    assert lab[1][1] == LIVRE
    assert lab[tamanho - 2][tamanho - 1] == LIVRE

def testar_labirinto_com_saida():
    lab = [
    [PAREDE, PAREDE, PAREDE, PAREDE, PAREDE,],
    [PAREDE, LIVRE, LIVRE, PAREDE, PAREDE,],
    [PAREDE, PAREDE, LIVRE, PAREDE, PAREDE,],
    [PAREDE, LIVRE, LIVRE, LIVRE, LIVRE,],
    [PAREDE, PAREDE, PAREDE, PAREDE,PAREDE],
]
    assert saida(lab) == True

def testar_sem_saida():
    lab = [
        [PAREDE, PAREDE, PAREDE, PAREDE, PAREDE,],
        [PAREDE, LIVRE, LIVRE, PAREDE, PAREDE,],
        [PAREDE, PAREDE, PAREDE, PAREDE, PAREDE,],
        [PAREDE, PAREDE, PAREDE, PAREDE, PAREDE,],
        [PAREDE, PAREDE, PAREDE, PAREDE, PAREDE],
    ]
    assert saida(lab) == False 