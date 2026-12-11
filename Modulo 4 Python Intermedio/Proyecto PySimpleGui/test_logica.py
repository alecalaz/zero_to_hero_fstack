import pytest
from logica import convertir_monto,validar_fecha, Movimiento, GestorFinanzas, Categoria
from datetime import datetime, timedelta


def test_convertir_monto_entero():
    #arrange
    monto_esperado = 4500

    #act
    resultado = convertir_monto('4500')

    #assert

    assert resultado == monto_esperado


def test_convertir_monto_invalido_lanza_error():
    #arrange
    texto_invalido = 'abc'

    #act + assert
    with pytest.raises(ValueError):
        convertir_monto(texto_invalido)


def test_validar_fecha_futura_lanza_error():
    #arrange
    hoy = datetime.now()
    manana = hoy + timedelta(days=1)
    texto = manana.strftime("%d/%m/%Y")
    #act + assert
    with pytest.raises(ValueError):
        validar_fecha(texto)


def test_validar_fecha_valida():
    #arrange
    fecha_valida = '   27/11/2026  '
    esperado = '27/11/2026'
    #act
    resultado = validar_fecha(fecha_valida)
    #assert
    assert resultado == esperado


def test_validar_fecha_invalida():
    #arrange
    fecha_invalida = '2026-11-27'

    #act + assert
    with pytest.raises(ValueError):
        validar_fecha(fecha_invalida)


def test_movimiento_monto_negativo_lanza_error():
    #Arrange
    monto_negativo = -100
    
    #act + assert
    with pytest.raises(ValueError):
        Movimiento('Comida afuera', monto_negativo, 'comida', 'gasto', '27/11/2026')


@pytest.fixture
def gestor():
    return GestorFinanzas()

def test_agregar_categoria_duplicada_ignora_mayusculas(gestor):
    #arrange
    gestor.agregar_categoria(Categoria('Comida'))

    #act + assert
    with pytest.raises(ValueError):
        gestor.agregar_categoria(Categoria('comida'))


def test_categoria_nombre_vacio_lanza_error():
    #arrange
    nombre_vacio = ''

    #act + assert
    with pytest.raises(ValueError):
        Categoria(nombre_vacio)


def test_agregar_movimiento_sin_categoria_lanza_error(gestor):
    #arrange
    movimiento = Movimiento('Almuerzo', 4500, 'Comida', 'gasto', '27/11/2026')

    #act + assert
    with pytest.raises(ValueError):
        gestor.agregar_movimiento(movimiento)
