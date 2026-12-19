# Contribuir

Las contribuciones deben fortalecer la trazabilidad técnica y comunitaria del
prototipo, no introducir una caja negra por bajo una interfaz abierta.

## Antes de proponer cambios

- abra un issue que describa el problema territorial o técnico;
- indique qué datos, supuestos y unidades utiliza;
- distinga entre una implementación demostrable y un resultado científico;
- conserve una explicación de por qué una decisión fue aprobada, rechazada o
  marcada como desfavorable.

## Desarrollo local

```bash
cd escenarios-colectivos
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
```

## Criterios de revisión

- Las fórmulas deben incluir fuente, unidad y supuesto explícitos.
- Los límites biofísicos deben configurarse fuera del cálculo de los agentes.
- El comportamiento nuevo debe incluir una prueba mínima.
- Los datos sintéticos no deben parecer observaciones reales.
- Toda georreferencia debe declarar precisión y incertidumbre.
- Los datos personales requieren consentimiento y minimización documentados.
