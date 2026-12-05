---
version: 1
visible: true
mostrar_bitacora: false
nombre: Simulador del Mundial 2026
nombre_en: 2026 World Cup Simulator
slug: simulador-mundial-2026
slugs_anteriores: []
descripcion: "Modelo Elo + Dixon-Coles que simula 50.000 veces el Mundial 2026 y estima la probabilidad de cada selección de avanzar por ronda y salir campeón."
descripcion_en: "Elo + Dixon-Coles model that simulates the 2026 World Cup 50,000 times to estimate each team's odds of reaching every round and winning it."
estado: terminado
fecha_inicio: 2026-06
fecha_fin: 2026-07
ultima_actividad: 2026-07
destacado: false
tecnologias: [Python, pandas, NumPy, SciPy, matplotlib, pytest]
servicios: []
links:
  demo: null
  repo: null
  otros: []
imagen:
  archivo: imagenes/simulador-mundial-2026.png
  alt: "Probabilidad de ser campeón de las 15 selecciones favoritas y curva de calibración del modelo contra la frecuencia real."
  alt_en: "Title odds for the 15 favourite teams and the model's calibration curve against observed frequency."
---

## Idea original
Predecir el Mundial 2026 con un modelo propio basado en resultados históricos y ver, por simulación, qué tan
probable es que cada selección avance de ronda y salga campeona.

## Original idea
Predict the 2026 World Cup with my own model built on historical results and use simulation to see how likely each
team is to advance through every round and win the title.

## Resultado
El esqueleto son los resultados históricos: un modelo de goles Dixon-Coles combinado con ratings Elo, validado con
backtesting sobre los Mundiales 2010–2022 y con una curva de calibración pegada a la ideal. Las capas de ajuste solo
quedan si mejoran la calibración (quedaron localía de los anfitriones y altitud). Simula el cuadro 50.000 veces, da
para cada partido la probabilidad de cada resultado y el marcador más probable, y se actualiza con los resultados
reales. Antes del primer partido acertó 11 de los 12 ganadores de grupo, 5 de los 8 cuartofinalistas, 3 de los 4
semifinalistas y la final exacta, España–Argentina (le daba 51 a 49 a Argentina; ganó España 1-0 en el alargue).
Es un proyecto local, sin repo público.

## Outcome
Its backbone is historical results: a Dixon-Coles goal model combined with Elo ratings, backtested on the 2010–2022
World Cups, with a calibration curve close to ideal. Adjustment layers only stay if they improve calibration (host
advantage and altitude made the cut). It simulates the bracket 50,000 times, gives each match's outcome
probabilities and most likely score, and updates with real results. Before the first match it called 11 of the 12
group winners, 5 of the 8 quarter-finalists, 3 of the 4 semi-finalists and the exact final, Spain vs Argentina (it
gave Argentina 51 to 49; Spain won 1-0 in extra time). It's a local project with no public repo.

## Hitos
- 2026-06-10 — Primera versión: Elo, Dixon-Coles y backtesting sobre los Mundiales 2010–2022 con curva de calibración.
- 2026-06-19 — Simulación Monte Carlo del cuadro completo (50.000 torneos) y reporte en español.
- 2026-06-30 — Reporte actualizado con los resultados reales del torneo y explorador interactivo de escenarios.
- 2026-07-19 — La final real fue la que el modelo proyectaba desde antes del torneo: España–Argentina (ganó España 1-0 en el alargue).
- 2026-06-27 — Fase de grupos: el pronóstico previo acertó 11 de los 12 ganadores, el orden exacto de 5 grupos y 19 de los 24 clasificados directos.
- 2026-07-03 — Dieciseisavos: con los grupos ya jugados, acertó 13 de los 16 que pasaron a octavos, incluida Noruega sobre Costa de Marfil, y dos marcadores exactos.
- 2026-07-15 — Semifinales: 3 de los 4 semifinalistas del pronóstico previo, con España ganándole a Francia como proyectaba.

## Milestones
- 2026-06-10 — First version: Elo, Dixon-Coles and backtesting on the 2010–2022 World Cups with a calibration curve.
- 2026-06-19 — Monte Carlo simulation of the full bracket (50,000 tournaments) and a report in Spanish.
- 2026-06-30 — Report updated with the tournament's real results and an interactive scenario explorer.
- 2026-07-19 — The actual final was the one the model projected before the tournament: Spain vs Argentina (Spain won 1-0 in extra time).
- 2026-06-27 — Group stage: the pre-tournament forecast called 11 of the 12 group winners, the exact order of 5 groups and 19 of the 24 automatic qualifiers.
- 2026-07-03 — Round of 32: with the groups finished, it called 13 of the 16 teams that reached the last 16, including Norway over Ivory Coast, plus two exact scores.
- 2026-07-15 — Semi-finals: 3 of the 4 semi-finalists from the pre-tournament forecast, with Spain beating France as projected.
