from datetime import datetime

from wordle_utils import es_palabra_valida, calcula_minutos_y_segundos, quitar_letra, marcar_verdes

def test_es_palabra_valida():
    print("Probando es_palabra_valida...")
    assert es_palabra_valida("casar") == True
    assert es_palabra_valida("casa") == False
    assert es_palabra_valida("casarr") == False
    assert es_palabra_valida("c4sar") == False
    assert es_palabra_valida("casa ") == False
    assert es_palabra_valida(" casa") == False
    assert es_palabra_valida("CASAR") == True

def test_calcula_minutos_y_segundos():
    assert calcula_minutos_y_segundos(datetime(2024, 1, 1, 23, 0, 0), datetime(2024, 1, 1, 23, 0, 30))==(0, 30)
    assert calcula_minutos_y_segundos(datetime(2024, 1, 1, 23, 0, 0), datetime(2024, 1, 1, 23, 3, 45))==(3, 45)
    assert calcula_minutos_y_segundos(datetime(2024, 1, 1, 23, 0, 0), datetime(2024, 1, 2, 0, 1, 15))==(61, 15)

def test_quitar_letra():
    assert quitar_letra("casar", "a") == "csar"
    assert quitar_letra("casar", "c") == "asar"
    assert quitar_letra("casar", "r") == "casa"
    assert quitar_letra("casar", "z") == "casar"
    assert quitar_letra("aaaaa", "a") == "aaaa"

def test_marcar_verdes():
    print("Probando marcar_verdes...")
    assert marcar_verdes("casar", "polio") == ("_____", "casar")
    assert marcar_verdes("casar", "casar") == ("VVVVV", "")
    assert marcar_verdes("casar", "cazar") == ("VV_VV", "s")
    assert marcar_verdes("casar", "secta") == ("_____", "casar")
    assert marcar_verdes("casar", "sacar") == ("_V_VV","cs")
    assert marcar_verdes("casar", "peras") == ("___V_", "casr")

#test_es_palabra_valida()
#test_calcula_minutos_y_segundos()
#test_quitar_letra()
test_marcar_verdes()


print("✅Todas las pruebas pasaron correctamente.")
