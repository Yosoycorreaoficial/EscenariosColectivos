import json
from pathlib import Path

from escenarios_colectivos import (
    GrafoTerritorial,
    NodoTerritorial,
    IntervencionPropuesta,
    ejecutar_auditoria_territorial,
)


def main() -> None:
    base = Path(__file__).resolve().parents[2]
    proyecto = json.loads(
        (base / "datos_ejemplo" / "proyecto.json").read_text(encoding="utf-8")
    )
    limites = json.loads(
        (base / "datos_ejemplo" / "limites.json").read_text(encoding="utf-8")
    )

    territorio = GrafoTerritorial()
    for datos_nodo in proyecto["nodos"]:
        territorio.agregar_nodo(NodoTerritorial(**datos_nodo))

    escenarios = [
        IntervencionPropuesta(**datos_escenario)
        for datos_escenario in proyecto["escenarios"]
    ]
    resultado = ejecutar_auditoria_territorial(
        territorio,
        escenarios,
        limites,
    )
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
