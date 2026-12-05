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
quedan si mejoran la calibración: quedaron localía de los anfitriones y altitud de las sedes. Simula el cuadro
completo 50.000 veces, da para cada partido la probabilidad de cada resultado y el marcador más probable, y se
actualiza con los resultados reales. Antes del primer partido, su cuadro más probable ya era la final real,
España–Argentina, con España ganándole a Francia en semifinales; le daba la final a Argentina por 51 a 49 y la ganó
España 1-0 en el alargue. Es un proyecto local, sin repo público.

## Outcome
Its backbone is historical results: a Dixon-Coles goal model combined with Elo ratings, backtested on the 2010–2022
World Cups, with a calibration curve close to ideal. Adjustment layers only stay if they improve calibration: host
advantage and venue altitude made the cut. It simulates the full bracket 50,000 times, gives each match's outcome
probabilities and most likely score, and updates with real results. Before the first match, its most likely
bracket already had the actual final, Spain vs Argentina, with Spain beating France in the semis; it gave Argentina
the final 51 to 49, and Spain won it 1-0 in extra time. It's a local project with no public repo.

## Hitos
- 2026-06-10 — Primera versión: Elo, Dixon-Coles y backtesting sobre los Mundiales 2010–2022 con curva de calibración.
- 2026-06-19 — Simulación Monte Carlo del cuadro completo (50.000 torneos) y reporte en español.
- 2026-06-30 — Reporte actualizado con los resultados reales del torneo y explorador interactivo de escenarios.
- 2026-07-19 — La final real fue la que el modelo proyectaba desde antes del torneo: España–Argentina (ganó España 1-0 en el alargue).

## Milestones
- 2026-06-10 — First version: Elo, Dixon-Coles and backtesting on the 2010–2022 World Cups with a calibration curve.
- 2026-06-19 — Monte Carlo simulation of the full bracket (50,000 tournaments) and a report in Spanish.
- 2026-06-30 — Report updated with the tournament's real results and an interactive scenario explorer.
- 2026-07-19 — The actual final was the one the model projected before the tournament: Spain vs Argentina (Spain won 1-0 in extra time).
