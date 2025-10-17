# Importaciones de pytest y librería de mocking
import pytest
from unittest.mock import Mock

# Importaciones de los servicios y DTOs a probar
from Test_prue_back_2.application.Services.test_service import TestService
from Test_prue_back_2.domain.models.test import TestModel

# Fixture para crear una instancia del servicio con un repositorio mockeado
@pytest.fixture
def test_service():
    # Mock del repositorio
    mock_repository = Mock()
    # Instancia del servicio con el repositorio mockeado
    service = TestService(repository=mock_repository)
    return service, mock_repository

# Caso de prueba de éxito para agregar un test
def test_add_test_success(test_service):
    # Desempacar la tupla del fixture
    service, mock_repository = test_service

    # Configuración del mock
    mock_repository.add.return_value = None  # Simular que el método add no tiene retorno

    # Data de prueba
    test_data = TestModel(id=1, name="Test Name")

    # Llamada al método del servicio
    result = service.add(test_data)

    # Verificación: asegurar que el repositorio fue llamado correctamente
    mock_repository.add.assert_called_once_with(test_data)

    # Verificar que el resultado es el esperado
    assert result is None

# Caso de prueba para manejar una excepción al agregar un test
def test_add_test_failure(test_service):
    # Desempacar la tupla del fixture
    service, mock_repository = test_service

    # Configuración del mock para lanzar una excepción
    mock_repository.add.side_effect = Exception("Error al añadir el test")

    # Data de prueba
    test_data = TestModel(id=1, name="Test Name")

    # Llamada al método del servicio y manejo de la excepción esperada
    with pytest.raises(Exception) as excinfo:
        service.add(test_data)

    # Verificación: el mensaje de excepción es como se esperaba
    assert str(excinfo.value) == "Error al añadir el test"
