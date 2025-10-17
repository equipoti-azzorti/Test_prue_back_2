# Importaciones de pytest y clases/modelos a testear
import pytest
from Test_prue_back_2.domain.models.test import TestModel

# Caso de prueba para la creación de una instancia de TestModel con datos válidos
def test_create_test_model_success():
    # Instanciar con datos válidos
    test_model_instance = TestModel(id=1, name="Test Valid Name")

    # Afirmaciones para verificar el estado del objeto
    assert test_model_instance.id == 1
    assert test_model_instance.name == "Test Valid Name"

# Caso de prueba para manejar valores inválidos en la creación de instancia de TestModel
@pytest.mark.parametrize("id, name", [
    (None, "Test Name"),  # ID no puede ser None
    (1, None),  # name no puede ser None
    (1, "")  # name no puede ser una cadena vacía
])
def test_create_test_model_failure(id, name):
    # Test para verificar que la creación con datos inválidos lanza una ValueError
    with pytest.raises(ValueError):
        TestModel(id=id, name=name)