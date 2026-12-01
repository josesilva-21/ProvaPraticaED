import random
from parte2banco import banco, chega_clinte, transacao


def test_transacao():
    for _ in range(30):
        assert transacao() in (60, 90, 120)


def test_chega_clinte():
    assert isinstance(chega_clinte(), bool)


def test_expediente():
    resultado = banco(expediente=0)
    
    assert resultado["clientes"] == 0
    assert resultado["medio"] == 0.0
    assert resultado["extra"] == 0.0


def test_banco():
    random.seed(42)
    resultado = banco(expediente=3600, num_guinches=3)
    
    assert resultado["clientes"] > 0
    assert resultado["medio"] >= 0
    assert resultado["extra"] >= 0