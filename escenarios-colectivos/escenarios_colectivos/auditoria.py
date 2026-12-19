import numpy as np
from dataclasses import dataclass
from typing import Dict, List
from .grafo import GrafoTerritorial
from .agentes import AgenteBiodiversidad, AgenteEquidad, AgenteMemoria, AgenteSuficiencia

@dataclass
class IntervencionPropuesta:
    nombre: str
    nodo_objetivo: str
    cambio_permeabilidad: float
    consumo_hidrico_m3_dia: float
    generacion_empleo_local: int
    impacto_trafico_pesado: float
    destruccion_memoria: float

def ejecutar_auditoria_territorial(
    territorio: GrafoTerritorial,
    escenarios: List[IntervencionPropuesta],
    limites_biofisicos: Dict
) -> Dict:
    agentes = [
        AgenteBiodiversidad("Biodiversidad_Cuenca", "Protección metabólica"),
        AgenteEquidad("Justicia_Espacial", "No externalización de riesgos"),
        AgenteMemoria("Memoria_Biocultural", "Defensa del territorio vivido"),
        AgenteSuficiencia("Suficiencia_Material", "Utilidad social vs. consumo")
    ]
    features = []
    for proyecto in escenarios:
        evaluaciones = [ag.evaluar(territorio, proyecto, limites_biofisicos) for ag in agentes]
        vetos = [ev["agente"] for ev in evaluaciones if ev["veto_duro"]]
        puntaje_global = float(np.mean([ev["puntaje"] for ev in evaluaciones]))
        estado = "RECHAZADO_POR_VETO" if vetos else ("APROBADO_CON_CONDICIONES" if puntaje_global > 0 else "DESFAVORABLE")
        nodo = territorio.grafo.nodes[proyecto.nodo_objetivo]["data"]
        features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": list(nodo.coords)},
            "properties": {
                "escenario": proyecto.nombre,
                "estado_auditoria": estado,
                "vetos_activos": vetos,
                "indice_equilibrio_territorial": round(puntaje_global, 3),
                "cota_inundacion_proyectada_m": round(abs(proyecto.cambio_permeabilidad) * 1.8, 2),
                "desglose_xai": evaluaciones
            }
        })
    return {
        "type": "FeatureCollection",
        "metadata": {"sistema": "EscenariosColectivos v0.1.0", "auditoria_etica": True},
        "features": features
    }
