from escenarios_colectivos import (
    GrafoTerritorial,
    NodoTerritorial,
    IntervencionPropuesta,
    ejecutar_auditoria_territorial
)

def test_veto_biofisico_por_impermeabilizacion():
    mapa = GrafoTerritorial()
    mapa.agregar_nodo(NodoTerritorial(
        id="n1", nombre="Cuenca Alta", tipo="agricola",
        coords=(-99.13, 19.43), permeabilidad_suelo=0.80,
        valor_memoria_biocultural=0.5, poblacion_vulnerable=100, acceso_servicios=0.5
    ))
    limites = {"permeabilidad_minima": 0.50, "extraccion_maxima_m3": 100.0}
    proyecto_extractivo = IntervencionPropuesta(
        nombre="Plancha Concreto", nodo_objetivo="n1",
        cambio_permeabilidad=-0.70, consumo_hidrico_m3_dia=50.0,
        generacion_empleo_local=10, impacto_trafico_pesado=0.5, destruccion_memoria=0.2
    )
    res = ejecutar_auditoria_territorial(mapa, [proyecto_extractivo], limites)
    props = res["features"][0]["properties"]
    assert props["estado_auditoria"] == "RECHAZADO_POR_VETO"
    assert "Biodiversidad_Cuenca" in props["vetos_activos"]
