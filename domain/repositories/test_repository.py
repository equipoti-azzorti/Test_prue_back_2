# Interfaz del repositorio (puerto)
from abc import ABC, abstractmethod
from typing import List, Optional
from Test_prue_back_2.domain.models.test import Test

class TestRepository(ABC):
    @abstractmethod
    def get_by_id(self, test_id: int) -> Optional[Test]:
        pass

    @abstractmethod
    def get_all(self) -> List[Test]:
        pass

    @abstractmethod
    def add(self, test: Test) -> Test:
        pass

    @abstractmethod
    def update(self, test: Test) -> Test:
        pass

    @abstractmethod
    def delete(self, test_id: int) -> bool:
        pass

    @abstractmethod
    def get_by_name(self, func_nomb: str) -> Optional[Test]:
        pass

Continuaré con los archivos restantes en un segundo mensaje siguiendo las mismas pautas para cumplir con los límites de texto.