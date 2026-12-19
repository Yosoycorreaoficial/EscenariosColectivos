# EscenariosColectivos
**Mapeo social, auditoría territorial y simulación multiagente de escenarios híbridos mediante proyección espacial encarnada.**

## Manifiesto Fundacional
El territorio no es un contenedor vacío ni una superficie neutra a la espera de optimización algorítmica; es un espacio social en disputa permanente. **EscenariosColectivos** nace como una infraestructura abierta de contra-mapeo, auditoría ética y prospección prefigurativa que devuelve a las comunidades la capacidad de modelar, cuestionar y materializar sus propios horizontes espaciales.

## Instalación como Biblioteca
```bash
pip install -e .
```

## Uso Rápido
```python
from escenarios_colectivos import (
    GrafoTerritorial,
    NodoTerritorial,
    IntervencionPropuesta,
    ejecutar_auditoria_territorial
)

mapa = GrafoTerritorial()
mapa.agregar_nodo(NodoTerritorial(
    id="predio_norte", nombre="Zona Agrícola", tipo="agricola",
    coords=(-99.1332, 19.4326), permeabilidad_suelo=0.85,
    valor_memoria_biocultural=0.80, poblacion_vulnerable=200, acceso_servicios=0.4
))

limites = {"permeabilidad_minima": 0.45, "extraccion_maxima_m3": 150.0}
proyecto = IntervencionPropuesta(
    nombre="Centro Agroecológico", nodo_objetivo="predio_norte",
    cambio_permeabilidad=-0.05, consumo_hidrico_m3_dia=40.0,
    generacion_empleo_local=120, impacto_trafico_pesado=0.1, destruccion_memoria=0.05
)

resultado_geojson = ejecutar_auditoria_territorial(mapa, [proyecto], limites)
```
