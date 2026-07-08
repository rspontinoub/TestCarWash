import pytest
import math

# ==========================================
# ANALISI DEI VALORI LIMITE (Boundary Value)
# ==========================================

def test_bva_limite_zero_elementi_da_pescare():
    # Criterio: k=0. Il limite inferiore consentito per k.
    # Ci aspettiamo 1, perché c'è 1 solo modo per scegliere 0 elementi (l'insieme vuoto).
    assert math.comb(5, 0) == 1

def test_bva_limite_ugualianza():
    # Criterio: n=k. Il confine in cui gli elementi da pescare equivalgono al totale.
    assert math.comb(5, 5) == 1

def test_bva_limite_k_maggiore_di_n():
    # Criterio: k = n + 1. Il primo valore fuori dal range logico ammissibile, 
    # ma la libreria specifica che deve restituire 0 (non si possono prendere 6 palline da un sacchetto di 5).
    assert math.comb(5, 6) == 0

def test_bva_limite_n_negativo():
    # Criterio: n = -1. Primo valore intero negativo. 
    # La specifica dice che solleva ValueError.
    with pytest.raises(ValueError):
        math.comb(-1, 2)

def test_bva_limite_k_negativo():
    # Criterio: k = -1.
    with pytest.raises(ValueError):
        math.comb(5, -1)


# ==========================================
# CLASSI DI EQUIVALENZA (Equivalence Classes)
# ==========================================

def test_ce_calcolo_valido_generico():
    # Criterio: n > k > 0. Classe "Happy Path" per interi positivi normali.
    # 5! / (2! * 3!) = 120 / (2 * 6) = 10
    assert math.comb(5, 2) == 10

def test_ce_input_tipo_errato_float():
    # Criterio: n o k non sono di tipo int (Classe di equivalenza dei Tipi errati).
    # La specifica dice che lancia TypeError.
    with pytest.raises(TypeError):
        math.comb(5.5, 2)

def test_ce_input_tipo_errato_string():
    # Criterio: stringa passata al posto dell'intero.
    with pytest.raises(TypeError):
        math.comb("5", 2)