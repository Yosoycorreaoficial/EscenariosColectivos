import numpy as np
from typing import Dict
from .grafo import GrafoTerritorial, NodoTerritorial

class AgenteTerritorial:
    def __init__(self, nombre: str, mandato: str):
        self.nombre = nombre
        self.mandato = mandato

    def evaluar(self, territorio: GrafoTerritorial, proyecto, limites: Dict) -> Dict:
        raise NotImplementedError

class AgenteBiodiversidad(AgenteTerritorial):
    def evaluar(self, territorio: GrafoTerritorial, proyecto, limites: Dict) -> Dict:
        nodo: NodoTerritorial = territorio.grafo.nodes[proyecto.nodo_objetivo]["data"]
        nueva_permeabilidad = max(0.0, nodo.permeabilidad_suelo + proyecto.cambio_permeabilidad)
        viola_suelo = nueva_permeabilidad < limites["permeabilidad_minima"]
        viola_agua = proyecto.consumo_hidrico_m3_dia > limites["extraccion_maxima_m3"]
        veto = viola_suelo or viola_agua
        puntaje = -1.0 if veto else (nueva_permeabilidad - 0.5)
        razon = []
        if viola_suelo:
            razon.append(f"Permeabilidad cae a {nueva_permeabilidad:.2f} (mínimo: {limites['permeabilidad_minima']})")
        if viola_agua:
            razon.append(f"Consumo hídrico ({proyecto.consumo_hidrico_m3_dia} m3/d) excede recarga")
        return {
            "agente": self.nombre,
            "puntaje": round(puntaje, 2),
            "veto_duro": veto,
            "justificacion_xai": "; ".join(razon) if razon else "Dentro de los límites metabólicos."
        }

class AgenteEquidad(AgenteTerritorial):
    def evaluar(self, territorio: GrafoTerritorial, proyecto, limites: Dict) -> Dict:
        riesgos = territorio.propagar_impacto_hidrico(proyecto.nodo_objetivo, proyecto.cambio_permeabilidad)
        poblacion_afectada = sum(
            territorio.grafo.nodes[nid]["data"].poblacion_vulnerable
            for nid, r in riesgos.items() if r > 0.4
        )
        penalizacion = (poblacion_afectada / 1000.0) * 0.5 + (proyecto.impacto_trafico_pesado * 0.6)
        beneficio = min(0.5, proyecto.generacion_empleo_local / 500.0)
        puntaje = float(np.clip(beneficio - penalizacion, -1.0, 1.0))
        return {
            "agente": self.nombre,
            "puntaje": round(puntaje, 2),
            "veto_duro": False,
            "justificacion_xai": f"Expone a {poblacion_afectada} habitantes vulnerables a riesgo hídrico/vial."
        }

class AgenteMemoria(AgenteTerritorial):
    def evaluar(self, territorio: GrafoTerritorial, proyecto, limites: Dict) -> Dict:
        nodo: NodoTerritorial = territorio.grafo.nodes[proyecto.nodo_objetivo]["data"]
        perdida = nodo.valor_memoria_biocultural * proyecto.destruccion_memoria
        puntaje = float(np.clip(1.0 - (perdida * 2.0), -1.0, 1.0))
        return {
            "agente": self.nombre,
            "puntaje": round(puntaje, 2),
            "veto_duro": perdida > 0.6,
            "justificacion_xai": f"Pérdida proyectada de {perdida*100:.0f}% del tejido histórico."
        }

class AgenteSuficiencia(AgenteTerritorial):
    def evaluar(self, territorio: GrafoTerritorial, proyecto, limites: Dict) -> Dict:
        relacion = proyecto.generacion_empleo_local / max(1.0, proyecto.consumo_hidrico_m3_dia)
        puntaje = float(np.clip((relacion * 0.5) - 0.2, -1.0, 1.0))
        return {
            "agente": self.nombre,
            "puntaje": round(puntaje, 2),
            "veto_duro": False,
            "justificacion_xai": f"Eficiencia social: {relacion:.2f} empleos locales por m3 de agua."
        }
