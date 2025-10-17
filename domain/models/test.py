# Entidad de dominio pura sin dependencias externas
from dataclasses import dataclass
from datetime import datetime
from typing import List, Dict, Any

@dataclass
class TestResponse:
    codigo: int
    descripcion: str

@dataclass
class TestFuncion:
    nombre: str
    descripcion: str
    entrada: str
    salida: str
    selectedTable: List[str]
    selectedFields: List[str]
    camposCheckbox: List[str]
    habilitarFormulario: bool
    parametroSeleccionado: str
    backSeleccionado: str
    responses: List[TestResponse]
    metodo: str
    endpoint: str

@dataclass
class TestEntidad:
    nombre: str
    campos: str
    funciones: List[TestFuncion]

@dataclass
class Test:
    id: int
    func_nomb: str
    func_prop: str
    func_cont: str
    func_inst: str
    func_ejem: str
    func_enti: List[TestEntidad]
    FuncFunc: List[Dict[str, Any]]
    func_proceso: str
    ApiUrl: str
    archivos_subidos: List[str]
    cont_data: Dict[str, Any]
    created_at: datetime = None
    updated_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
        if self.updated_at is None:
            self.updated_at = datetime.now()

    def update_timestamp(self):
        self.updated_at = datetime.now()
