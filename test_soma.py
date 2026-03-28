from app import soma
import allure

def test_soma_positiva():
    with allure.step("Somando dois números positivos"):
        resultado = soma(2,3)
    allure.attach(str(resultado), name="resultado", attachment_type=allure.attachment_type.TEXT)
    assert resultado == 5

def test_soma_negativa():
    assert soma(-3,-4) == -7

def test_soma_maior_negativo():
    assert soma(-10,5) == -5

def test_soma_maior_positivo():
    assert soma(-5, 10) == 5

def test_erro():
    assert soma(2,3) == 5