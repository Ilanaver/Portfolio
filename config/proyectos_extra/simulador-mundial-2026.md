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
fecha_fin: 2026-06
ultima_actividad: 2026-06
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
El esqueleto del modelo son los resultados históricos: un modelo de goles Dixon-Coles combinado con ratings Elo,
validado con backtesting sobre los Mundiales 2010–2022 (Brier y log loss contra un baseline) y con una curva de
calibración pegada a la ideal. Encima van capas de ajuste opcionales, cada una con su intensidad, que solo quedan
activas si mejoran la calibración: quedaron localía de los anfitriones y altitud de las sedes. Simula el cuadro
completo 50.000 veces, se actualiza con los resultados reales del torneo, tiene un explorador interactivo de
escenarios y la integridad del cuadro se verificó en 10.000 torneos simulados sin violaciones de reglas. Es un
proyecto local, sin repo público.

## Outcome
The model's backbone is historical results: a Dixon-Coles goal model combined with Elo ratings, backtested on the
2010–2022 World Cups (Brier score and log loss against a baseline), with a calibration curve close to ideal. On top
of it sit optional adjustment layers, each with its own intensity, that only stay on if they improve calibration:
host advantage and venue altitude made the cut. It simulates the full bracket 50,000 times, updates with the
tournament's real results, has an interactive scenario explorer, and bracket integrity was checked across 10,000
simulated tournaments with zero rule violations. It's a local project with no public repo.

## Hitos
- 2026-06-10 — Primera versión: Elo, Dixon-Coles y backtesting sobre los Mundiales 2010–2022 con curva de calibración.
- 2026-06-19 — Simulación Monte Carlo del cuadro completo (50.000 torneos) y reporte en español.
- 2026-06-30 — Reporte actualizado con los resultados reales del torneo y explorador interactivo de escenarios.

## Milestones
- 2026-06-10 — First version: Elo, Dixon-Coles and backtesting on the 2010–2022 World Cups with a calibration curve.
- 2026-06-19 — Monte Carlo simulation of the full bracket (50,000 tournaments) and a report in Spanish.
- 2026-06-30 — Report updated with the tournament's real results and an interactive scenario explorer.
