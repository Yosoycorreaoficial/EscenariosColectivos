import networkx as nx
from dataclasses import dataclass
from typing import Dict, Tuple

@dataclass
class NodoTerritorial:
    id: str
    nombre: str
    tipo: str
    coords: Tuple[float, float]
    permeabilidad_suelo: float
    valor_memoria_biocultural: float
    poblacion_vulnerable: int
    acceso_servicios: float

class GrafoTerritorial:
    def __init__(self):
        self.grafo = nx.DiGraph()

    def agregar_nodo(self, nodo: NodoTerritorial) -> None:
        self.grafo.add_node(nodo.id, data=nodo)

    def conectar_flujo(self, origen: str, destino: str, tipo_flujo: str, peso: float) -> None:
        self.grafo.add_edge(origen, destino, tipo=tipo_flujo, peso=peso)

    def propagar_impacto_hidrico(self, nodo_id: str, delta_permeabilidad: float) -> Dict[str, float]:
        impactos = {}
        for _, vecino, datos in self.grafo.out_edges(nodo_id, data=True):
            if datos["tipo"] == "escorrentia_hidrica":
                riesgo = abs(delta_permeabilidad) * datos["peso"]
                impactos[vecino] = round(riesgo, 3)
        return impactos
