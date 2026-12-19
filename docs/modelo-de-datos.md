# Modelo de datos

## Nodo territorial

Un nodo representa una parcela, infraestructura, comunidad o zona de interés.

| Campo | Tipo | Significado |
|---|---|---|
| `id` | cadena | Identificador estable |
| `nombre` | cadena | Nombre legible |
| `tipo` | cadena | Categoría territorial |
| `coords` | `(longitud, latitud)` | Posición del nodo |
| `permeabilidad_suelo` | número 0–1 | Índice de permeabilidad |
| `valor_memoria_biocultural` | número 0–1 | Valor relativo de memoria |
| `poblacion_vulnerable` | entero | Población expuesta |
| `acceso_servicios` | número 0–1 | Índice relativo de acceso |

Los índices son variables sintéticas hasta que exista una metodología de
calibración y fuente de datos documentada.

## Intervención propuesta

| Campo | Tipo | Significado |
|---|---|---|
| `nombre` | cadena | Nombre del escenario |
| `nodo_objetivo` | cadena | Nodo afectado |
| `cambio_permeabilidad` | número | Cambio sobre el índice 0–1 |
| `consumo_hidrico_m3_dia` | número | Consumo diario estimado |
| `generacion_empleo_local` | entero | Empleo local estimado |
| `impacto_trafico_pesado` | número | Índice relativo de impacto |
| `destruccion_memoria` | número 0–1 | Fracción relativa destruida |

## Resultado GeoJSON

La salida es una `FeatureCollection`. Cada escenario aparece como una
`Feature` de tipo `Point` con propiedades que incluyen:

- `escenario`;
- `estado_auditoria`;
- `vetos_activos`;
- `indice_equilibrio_territorial`;
- `cota_inundacion_proyectada_m`;
- `desglose_xai`.

No se debe interpretar la cota de inundación actual como una estimación
hidráulica. En el prototipo es una señal demostrativa derivada de la
impermeabilización.
