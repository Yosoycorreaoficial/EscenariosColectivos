package escenarios_colectivos.gobernanza

default permitir = false

permitir {
  input.permeabilidad >= input.limites.permeabilidad_minima
  input.consumo_hidrico_m3_dia <= input.limites.extraccion_maxima_m3
}
