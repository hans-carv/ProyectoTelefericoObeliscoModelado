# Modelado y Simulación de Eventos Discretos — Estación "Obelisco" (Línea Morada, Mi Teleférico)

Proyecto académico desarrollado para la materia **Modelado, Dinámica de Sistemas y Simulación** (Universidad Católica Boliviana "San Pablo" – La Paz, 2026).

## Descripción del Proyecto
El estudio modela mediante **Simulación de Eventos Discretos (DES)** en **ProModel** y validación estadística en **Python** el flujo de ingreso, compra/validación de pasajes y embarque de pasajeros en hora pico en la estación **Obelisco** (Línea Morada de Mi Teleférico), con el objetivo de identificar el cuello de botella principal y evaluar escenarios de mejora operativa.

## Estructura del Repositorio
* `EscenarioBase/` — Modelo en ProModel de la configuración actual (2 boleterías, 4 molinetes, 80% boletería / 20% tarjeta).
* `Escenario1/` — Modelo en ProModel con carril/molinete exprés de pago digital (50% tarjeta / 50% boletería, manteniendo 2 ventanillas).
* `Escenario2/` — Modelo en ProModel con ampliación a 3 ventanillas en boletería (80% boletería / 20% tarjeta).
* `SimulacionTeleferico/` — Script de análisis estadístico en Python (`ModeloTeleferico.py`) y gráficos generados en alta resolución (`ajuste_distribuciones_obelisco.png`, `comparacion_escenarios_obelisco.png`).

## Resultados Principales (10 réplicas por escenario)

| Indicador | Escenario Base (2 Bol / 20% Tarjeta) | Escenario 1 (2 Bol / 50% Tarjeta) | Escenario 2 (3 Bol / 20% Tarjeta) |
| :--- | :---: | :---: | :---: |
| **Tiempo total en sistema (s)** | 478.68 | **214.68** | 245.70 |
| **Espera total promedio por pasajero (s)** | 250.02 | **10.68** | 15.06 |
| **Cola promedio en boletería (personas)** | 103.44 | **10.12** | 16.01 |
| **Utilización de boletería (%)** | 96.84% | **80.79%** | 84.69% |
| **Pasajeros embarcados en 1 hora** | 871.50 | **1110.50** | 1083.80 |

**Conclusión recomendada:** Implementar el **Escenario 1** (carril exprés con tarjeta recargable al 50%), ya que reduce el tiempo total en el sistema en un **55.2%** ($p < 0.0001$), supera estadísticamente la apertura de una tercera ventanilla y aprovecha la capacidad instalada de los molinetes sin inversión en infraestructura física.

## Ejecución del Análisis en Python
```bash
pip install numpy scipy matplotlib
python SimulacionTeleferico/ModeloTeleferico.py
