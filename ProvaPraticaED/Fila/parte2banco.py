import random
from fila import Fila

Fim = 14400

def chega_clinte():
    return random.randint(0, 29) == 0


def transacao():
    escolha = random.randint(0, 2)
    if escolha == 0:
        return 60
    elif escolha == 1:
        return 90
    else:
        return 120


def banco(expediente: int = Fim, num_guinches: int = 3):
    guinches = [0] * num_guinches
    fila_atendimento = Fila()

    cronometro = 0
    clientes_atendidos = 0
    tempo_de_espera = 0.0


    while (cronometro < expediente) or (not fila_atendimento.vazia()):
        if chega_clinte()and (cronometro < expediente):
            fila_atendimento.enfileirar(cronometro)

        for i in range(num_guinches):
            if guinches[i] == 0 and (not fila_atendimento.vazia()):
                hora_chegada = fila_atendimento.desenfileirar()
                tempo_de_espera += (cronometro - hora_chegada) / 60
                guinches[i] = transacao()
                clientes_atendidos += 1

        for i in range(num_guinches):
            if guinches[i] > 0:
                guinches[i] -= 1

        cronometro += 1

    tempo_medio = (tempo_de_espera/clientes_atendidos) if clientes_atendidos > 0 else 0.0
    tempo_extra = max(0.0, (cronometro - expediente) / 60)

    return {
        "clientes": clientes_atendidos,
        "medio": tempo_medio,
        "extra": tempo_extra
    }

if __name__ == "__main__":
    resultado = banco()
    print(f"Total de clientes que foram atendidos: {resultado['clientes']}")
    print(f"Tempo médio de espera na fila: {resultado['medio']}")
    print(f"Tempo extra de expediente: {resultado['extra']}")