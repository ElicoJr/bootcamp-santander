from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum


class VehicleType(str, Enum):
    """Tipos de veículos disponíveis"""
    CAR = "car"
    TRUCK = "truck"
    MOTORCYCLE = "motorcycle"
    VAN = "van"


class TimeWindow(BaseModel):
    """Janela de tempo para serviços ou veículos"""
    start: int = Field(..., description="Início da janela (timestamp Unix ou minutos desde meia-noite)")
    end: int = Field(..., description="Fim da janela (timestamp Unix ou minutos desde meia-noite)")


class Location(BaseModel):
    """Localização geográfica"""
    longitude: float = Field(..., ge=-180, le=180, description="Longitude")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude")


class Garagem(BaseModel):
    """Garagem/Depósito de onde as equipes partem"""
    id: str = Field(..., description="ID único da garagem")
    nome: str = Field(..., description="Nome da garagem")
    location: Location = Field(..., description="Localização da garagem")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "garagem_1",
                "nome": "Garagem Centro",
                "location": {
                    "longitude": -46.6333,
                    "latitude": -23.5505
                }
            }
        }


class Equipe(BaseModel):
    """Equipe/Veículo que realizará os serviços"""
    id: str = Field(..., description="ID único da equipe")
    nome: str = Field(..., description="Nome da equipe")
    garagem_id: str = Field(..., description="ID da garagem de origem")
    vehicle_type: VehicleType = Field(default=VehicleType.CAR, description="Tipo de veículo")
    capacidade: List[int] = Field(default=[100], description="Capacidades do veículo (pode ter múltiplas dimensões)")
    skills: List[int] = Field(default=[], description="Habilidades da equipe (IDs)")
    time_window: Optional[TimeWindow] = Field(None, description="Janela de tempo de trabalho")
    breaks: Optional[List[TimeWindow]] = Field(None, description="Pausas/intervalos")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "equipe_1",
                "nome": "Equipe A",
                "garagem_id": "garagem_1",
                "vehicle_type": "car",
                "capacidade": [100],
                "skills": [1, 2],
                "time_window": {
                    "start": 480,  # 8:00 AM
                    "end": 1020    # 5:00 PM
                }
            }
        }


class Servico(BaseModel):
    """Serviço a ser realizado"""
    id: str = Field(..., description="ID único do serviço")
    nome: str = Field(..., description="Nome/descrição do serviço")
    location: Location = Field(..., description="Localização do serviço")
    duracao: int = Field(..., ge=0, description="Duração do serviço em minutos")
    demanda: List[int] = Field(default=[1], description="Demanda do serviço (deve corresponder às capacidades)")
    prioridade: int = Field(default=0, ge=0, le=100, description="Prioridade do serviço (0-100)")
    skills: List[int] = Field(default=[], description="Habilidades necessárias (IDs)")
    time_windows: Optional[List[TimeWindow]] = Field(None, description="Janelas de tempo permitidas")
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": "servico_1",
                "nome": "Manutenção Residencial",
                "location": {
                    "longitude": -46.6500,
                    "latitude": -23.5600
                },
                "duracao": 30,
                "demanda": [1],
                "prioridade": 50,
                "skills": [1],
                "time_windows": [
                    {
                        "start": 540,  # 9:00 AM
                        "end": 720     # 12:00 PM
                    }
                ]
            }
        }


class ProblemaRoteirizacao(BaseModel):
    """Problema completo de roteirização"""
    garagens: List[Garagem] = Field(..., description="Lista de garagens")
    equipes: List[Equipe] = Field(..., description="Lista de equipes")
    servicos: List[Servico] = Field(..., description="Lista de serviços")
    opcoes: Optional[Dict[str, Any]] = Field(
        default=None,
        description="Opções adicionais de otimização"
    )
    
    class Config:
        json_schema_extra = {
            "example": {
                "garagens": [
                    {
                        "id": "garagem_1",
                        "nome": "Garagem Centro",
                        "location": {"longitude": -46.6333, "latitude": -23.5505}
                    }
                ],
                "equipes": [
                    {
                        "id": "equipe_1",
                        "nome": "Equipe A",
                        "garagem_id": "garagem_1",
                        "vehicle_type": "car",
                        "capacidade": [100],
                        "skills": [1],
                        "time_window": {"start": 480, "end": 1020}
                    }
                ],
                "servicos": [
                    {
                        "id": "servico_1",
                        "nome": "Serviço 1",
                        "location": {"longitude": -46.6500, "latitude": -23.5600},
                        "duracao": 30,
                        "demanda": [1],
                        "prioridade": 50
                    }
                ]
            }
        }


class Rota(BaseModel):
    """Rota calculada para uma equipe"""
    equipe_id: str
    equipe_nome: str
    servicos: List[str]
    distancia_total: float
    tempo_total: int
    geometria: Optional[Any] = None


class ResultadoRoteirizacao(BaseModel):
    """Resultado da roteirização"""
    sucesso: bool
    rotas: List[Rota]
    servicos_nao_atendidos: List[str]
    custo_total: float
    tempo_computacao: float
    detalhes: Optional[Dict[str, Any]] = None
