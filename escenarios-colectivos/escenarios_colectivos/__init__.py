"""
EscenariosColectivos: Biblioteca de auditoría territorial, mapeo social y simulación multiagente.
"""

__version__ = "0.1.0"

from .grafo import GrafoTerritorial, NodoTerritorial
from .agentes import (
    AgenteTerritorial,
    AgenteBiodiversidad,
    AgenteEquidad,
    AgenteMemoria,
    AgenteSuficiencia,
)
from .auditoria import IntervencionPropuesta, ejecutar_auditoria_territorial

__all__ = [
    "GrafoTerritorial",
    "NodoTerritorial",
    "AgenteTerritorial",
    "AgenteBiodiversidad",
    "AgenteEquidad",
    "AgenteMemoria",
    "AgenteSuficiencia",
    "IntervencionPropuesta",
    "ejecutar_auditoria_territorial",
]
