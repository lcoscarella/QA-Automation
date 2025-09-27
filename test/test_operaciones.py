import pytest
import operaciones

def test_sumar():
    assert operaciones.sumar(2,4) == 6

# python -m pytest -v

# python -m pytest --html=report.html --self-contained-html

@pytest.mark.parametrize("a,b,esperado",[
    (2,5,7), #numeros positivos
    (-4,-2,-6), #numeros negativos
    (0,0,0) #numeros ceros
])
def test_sumar_varios(a,b,esperado):
    assert operaciones.sumar(a,b) == esperado

def test_restar_con_fixture(numeros):
    a,b = numeros
    assert operaciones.restar(a,b) == 0

def test_sumar_con_fixture(numeros):
    a,b = numeros
    assert operaciones.sumar(a,b) == 10


@pytest.mark.listo
def test_sumar_listo():
    assert operaciones.sumar(1,3) == 4

def test_estructura_dicc():

    data = {"nombre":"Luisa","edad":34}
    assert "nombre" in data
    assert "edad" in data

    assert isinstance(data["nombre"],str)
    assert isinstance(data["edad"],int)

def test_estructura_list():
    items = [{"id":1,"id":2}]

    assert all("id" in item for item in items)