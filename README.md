# EscenariosColectivos

Motor abierto de **mapeo social, auditoría territorial y simulación multiagente**
orientado al diseño de futuros regenerativos.

> Estado: prototipo conceptual alfa. El núcleo Python del ZIP implementa una
> auditoría determinista de demostración; WebXR, gobernanza como código y
> capturas comunitarias descritas en `doc.txt` requieren integración adicional.

## Propósito

EscenariosColectivos propone convertir datos territoriales en una evaluación
explicable de escenarios urbanos. La plataforma busca dar a comunidades,
investigadores y planificadores herramientas para:

- mapear riesgos, cuidados y memoria biocultural;
- comparar escenarios antes de intervenir un territorio;
- aplicar límites biofísicos como restricciones explícitas;
- identificar qué población absorbe los costos de una intervención;
- comunicar resultados de forma situada mediante capas espaciales y estímulos.

El proyecto adopta una perspectiva de geografía crítica: los datos no son
neutrales y la eficiencia técnica no puede prevalecer sobre los límites
ecológicos ni sobre la justicia redistributiva.

## Contenido del prototipo

- [`escenarios-colectivos/`](escenarios-colectivos/): biblioteca Python alfa.
- [`gobernanza/`](gobernanza/): contratos conceptuales para reglas y límites.
- [`cliente_movil_xr/`](cliente_movil_xr/): ubicación reservada para el visor móvil.
- [`datos_ejemplo/`](datos_ejemplo/): datos reproducibles para pruebas locales.
- [`docs/`](docs/): arquitectura, modelo de datos y criterios de desarrollo.
- [`doc.txt`](doc.txt): resumen ejecutivo y diseño funcional original.

## Inicio rápido

Requiere Python 3.10 o superior.

```bash
cd escenarios-colectivos
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
```

Ejemplo mínimo:

```python
from escenarios_colectivos import (
    GrafoTerritorial,
    NodoTerritorial,
    IntervencionPropuesta,
    ejecutar_auditoria_territorial,
)

territorio = GrafoTerritorial()
territorio.agregar_nodo(NodoTerritorial(
    id="predio_norte",
    nombre="Zona agrícola",
    tipo="agricola",
    coords=(-99.1332, 19.4326),
    permeabilidad_suelo=0.85,
    valor_memoria_biocultural=0.80,
    poblacion_vulnerable=200,
    acceso_servicios=0.4,
))

resultado = ejecutar_auditoria_territorial(
    territorio,
    [IntervencionPropuesta(
        nombre="Centro Agroecológico",
        nodo_objetivo="predio_norte",
        cambio_permeabilidad=-0.05,
        consumo_hidrico_m3_dia=40.0,
        generacion_empleo_local=120,
        impacto_trafico_pesado=0.1,
        destruccion_memoria=0.05,
    )],
    {
        "permeabilidad_minima": 0.45,
        "extraccion_maxima_m3": 150.0,
    },
)
```

## Principios rectores

1. **Sujeto colectivo:** priorizar a las comunidades que habitan y cuidan el
   territorio, no a usuarios aislados.
2. **Gobernanza verificable:** mantener reglas, umbrales y supuestos visibles.
3. **Conocimiento situado:** vincular los datos con experiencias observables en
   el territorio.
4. **Veto biofísico:** impedir aprobaciones que excedan límites ecológicos
   declarados.
5. **Explicabilidad:** registrar qué agente generó cada puntuación y por qué.
6. **Soberanía tecnológica:** usar formatos abiertos y permitir ejecución local
   o comunitaria.

## Alcance actual

El paquete instalado actualmente ofrece:

- una estructura `DiGraph` con nodos territoriales;
- propagación básica de impactos hídricos por aristas;
- cuatro agentes deterministas de demostración;
- vetos por permeabilidad, consumo de agua y memoria crítica;
- exportación de una `FeatureCollection` GeoJSON.

No implementa todavía:

- aprendizaje o deliberación entre agentes;
- ingestión y anonimización automática de datos;
- cálculo hidráulico calibrado;
- reglas OPA/Rego ejecutables;
- sincronización offline;
- georreferencia AR de producción;
- gobernanza comunitaria y revisión de datos.

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Modelo de datos](docs/modelo-de-datos.md)
- [Privacidad y participación](docs/privacidad.md)
- [Hoja de ruta](docs/roadmap.md)
- [Forma de contribuir](CONTRIBUTING.md)

## Licencia

Consulte [`LICENSE`](LICENSE).
