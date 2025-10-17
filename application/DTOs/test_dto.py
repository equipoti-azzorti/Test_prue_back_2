# DTOs para validación de datos de entrada
from pydantic import BaseModel, validator
from typing import List, Optional
from datetime import datetime

class TestResponseDTO(BaseModel):
    codigo: int
    descripcion: str

class TestFuncionDTO(BaseModel):
    nombre: str
    descripcion: str
    entrada: str
    salida: str
    selectedTable: List[str] = []
    selectedFields: List[str] = []
    camposCheckbox: List[str] = []
    habilitarFormulario: bool = True
    parametroSeleccionado: str
    backSeleccionado: str = ""
    responses: List[TestResponseDTO]
    metodo: str
    endpoint: str

class TestEntidadDTO(BaseModel):
    nombre: str
    campos: str
    funciones: List[TestFuncionDTO]

class TestCreateDTO(BaseModel):
    func_nomb: str
    func_prop: str
    func_cont: str
    func_inst: str
    func_ejem: str
    func_enti: List[TestEntidadDTO]
    FuncFunc: List[dict]
    func_proceso: str
    ApiUrl: str
    archivos_subidos: List[str]
    cont_data: dict

    @validator('func_nomb')
    def validate_func_nomb(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('El nombre de la función es requerido')
        return v.strip()
