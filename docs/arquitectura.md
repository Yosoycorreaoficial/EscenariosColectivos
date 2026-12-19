# Arquitectura del prototipo

## Resumen

La arquitectura prevista separa tres responsabilidades:

1. **Gobernanza como código:** reglas, umbrales y estatutos visibles.
2. **Núcleo de simulación:** grafo territorial, agentes y generación GeoJSON.
3. **Cliente móvil:** visualización y comunicación sensorial de resultados.

## Estado actual

| Capa | Estado | Contenido |
|---|---|---|
| Núcleo Python | Implementado parcialmente | Grafo, agentes deterministas y exportación GeoJSON |
| Gobernanza | Esqueleto conceptual | JSON Schema y estatutos futuros |
| Cliente móvil | Pendiente de integrar | Documentado en `doc.txt` |
| Prueba automatizada | Implementada parcialmente | Veto por impermeabilización |

## Flujo técnico previsto

```text
datos territoriales
  -> validación y anonimización
  -> grafo dirigido
  -> agentes de evaluación
  -> vetos y puntuaciones
  -> resultado GeoJSON
  -> visualización WebXR
```

## Núcleo Python

- `GrafoTerritorial` usa un `DiGraph` de NetworkX.
- Cada nodo contiene un `NodoTerritorial`.
- Las aristas describen tipos de flujo y peso.
- `ejecutar_auditoria_territorial` aplica los agentes y devuelve GeoJSON.

El cálculo es determinista. Los agentes no representan todavía modelos de
inteligencia artificial ni procesos deliberativos.

## Dependencias entre capas

El núcleo no debe depender del navegador ni de un servicio externo. El cliente
debe consumir archivos o respuestas GeoJSON sin contener reglas normativas
duplicadas. Las reglas comunitarias deben mantenerse en una fuente única dentro
de `gobernanza/`.

## Límites conocidos

- No existe persistencia de proyectos.
- No hay API HTTP.
- No hay autenticación.
- No existe cálculo hidráulico validado.
- No se garantiza precisión de localización.
