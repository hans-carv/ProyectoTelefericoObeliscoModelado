import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

# datos recolectados en campo en la estacion obelisco n 30
t_llegadas = np.array([
    5, 5, 2, 2, 4, 5, 5, 2, 5, 5, 2, 2, 2, 5, 3,
    4, 2, 8, 2, 4, 5, 2, 2, 2, 2, 4, 5, 5, 4, 5
], dtype=float)

t_boleteria = np.array([
    3.00, 13.88, 3.00, 8.73, 4.95, 12.70, 15.60, 35.34, 24.58, 8.74,
    6.71, 8.84, 17.48, 5.20, 11.13, 5.48, 10.70, 5.72, 5.28, 7.51,
    24.96, 10.60, 16.57, 9.02, 4.21, 10.00, 7.15, 7.00, 32.30, 22.40
])

pax_cabina = np.array([
    6, 2, 7, 5, 5, 6, 7, 3, 2, 3, 5, 6, 5, 4, 4,
    5, 5, 3, 6, 4, 6, 6, 4, 4, 5, 4, 3, 4, 5, 5
], dtype=float)

# estadisticos descriptivos y ajuste de distribuciones
print("--- 1. Estadisticos descriptivos y ajuste de distribuciones ---")
loc_exp, scale_exp = stats.expon.fit(t_llegadas, floc=0)
ks_exp = stats.kstest(t_llegadas, 'expon', args=(loc_exp, scale_exp))

shape_log, loc_log, scale_log = stats.lognorm.fit(t_boleteria, floc=0)
ks_log = stats.kstest(t_boleteria, 'lognorm', args=(shape_log, loc_log, scale_log))

print(f"Tiempo entre llegadas: Media = {t_llegadas.mean():.2f}s | DE = {t_llegadas.std(ddof=1):.2f}s -> Exponencial E({scale_exp:.2f})")
print(f"Tiempo servicio boleteria: Media = {t_boleteria.mean():.2f}s | DE = {t_boleteria.std(ddof=1):.2f}s -> Lognormal L({t_boleteria.mean():.2f}, {t_boleteria.std(ddof=1):.2f}) [KS p={ks_log.pvalue:.4f}]")
print(f"Pasajeros por cabina: Media = {pax_cabina.mean():.2f} | DE = {pax_cabina.std(ddof=1):.2f}\n")

# validacion estadistica del modelo base prueba t de una muestra n 10
print("--- 2. Validacion estadistica (modelo base vs realidad) ---")
fila_and_sim = np.array([10.06, 10.48, 10.23, 10.01, 10.34, 10.52, 10.36, 10.02, 10.68, 10.10])
fila_bol_sim = np.array([106.94, 109.20, 100.46, 114.31, 74.00, 103.27, 110.81, 134.55, 89.24, 91.62])

for nombre, datos, mu_0 in [("Fila Anden", fila_and_sim, 5.33), ("Fila Boleteria", fila_bol_sim, 83.33)]:
    t_stat, p_val = stats.ttest_1samp(datos, mu_0)
    ic95 = stats.t.interval(0.95, df=len(datos)-1, loc=datos.mean(), scale=datos.std(ddof=1)/np.sqrt(len(datos)))
    print(f"{nombre}: Media={datos.mean():.2f}, DE={datos.std(ddof=1):.2f}, mu0={mu_0}, t={t_stat:.4f}, p={p_val:.4f}, IC95=[{ic95[0]:.2f}, {ic95[1]:.2f}]")

# comparacion de escenarios en promodel pruebas t pareadas 10 replicas
print("\n--- 3. Comparacion de escenarios (tiempos en segundos) ---")
# tiempos promedio de espera por replica de minutos a segundos
wait_base = np.array([3.80, 4.55, 4.15, 4.44, 3.12, 4.00, 4.45, 5.67, 3.71, 3.78]) * 60
wait_esc1 = np.array([0.21, 0.13, 0.17, 0.20, 0.16, 0.22, 0.15, 0.24, 0.15, 0.15]) * 60  # 50 tarjeta 50 boleteria
wait_esc2 = np.array([0.35, 0.19, 0.19, 0.32, 0.22, 0.23, 0.36, 0.23, 0.17, 0.25]) * 60  # 3 boleterias

# tiempos totales en el sistema por replica segundos
sys_base = np.array([7.61, 8.33, 7.94, 8.27, 6.96, 7.81, 8.26, 9.48, 7.51, 7.61]) * 60
sys_esc1 = np.array([3.60, 3.46, 3.57, 3.62, 3.60, 3.68, 3.53, 3.63, 3.53, 3.56]) * 60
sys_esc2 = np.array([4.18, 4.02, 4.04, 4.19, 4.07, 4.11, 4.19, 4.08, 3.99, 4.08]) * 60

comparaciones = [
    ("Espera total: Base vs Escenario 1 (50% tarjeta)", wait_base, wait_esc1),
    ("Espera total: Base vs Escenario 2 (3 boleterias)", wait_base, wait_esc2),
    ("Espera total: Escenario 1 vs Escenario 2", wait_esc1, wait_esc2),
    ("Tiempo sistema: Base vs Escenario 1 (50% tarjeta)", sys_base, sys_esc1),
    ("Tiempo sistema: Base vs Escenario 2 (3 boleterias)", sys_base, sys_esc2),
    ("Tiempo sistema: Escenario 1 vs Escenario 2", sys_esc1, sys_esc2),
]

for etiqueta, a, b in comparaciones:
    diff = a - b
    t_stat, p_val = stats.ttest_rel(a, b)
    ic95 = stats.t.interval(0.95, df=9, loc=diff.mean(), scale=diff.std(ddof=1)/np.sqrt(10))
    print(f"{etiqueta} -> Dif. media = {diff.mean():.2f}s | t = {t_stat:.4f} | p = {p_val:.4e} | IC95 = [{ic95[0]:.2f}, {ic95[1]:.2f}]")

# graficos de ajuste de distribuciones y comparacion de escenarios
fig1, axes1 = plt.subplots(1, 2, figsize=(11, 4.3))

x1 = np.linspace(0, 10, 200)
axes1[0].hist(t_llegadas, bins=6, density=True, alpha=0.6, color='#2980b9', edgecolor='black', label='Datos reales (n=30)')
axes1[0].plot(x1, stats.expon.pdf(x1, loc=loc_exp, scale=scale_exp), 'r-', lw=2, label=f'Exponencial (media={scale_exp:.2f}s)')
axes1[0].set_title('Ajuste tiempo entre llegadas', fontweight='bold')
axes1[0].set_xlabel('Segundos (s)')
axes1[0].set_ylabel('Densidad de probabilidad')
axes1[0].legend()
axes1[0].grid(alpha=0.3)

x2 = np.linspace(0, 40, 200)
axes1[1].hist(t_boleteria, bins=8, density=True, alpha=0.6, color='#27ae60', edgecolor='black', label='Datos reales (n=30)')
axes1[1].plot(x2, stats.lognorm.pdf(x2, shape_log, loc=loc_log, scale=scale_log), 'r-', lw=2, label=f'Lognormal (media={t_boleteria.mean():.2f}s, de={t_boleteria.std(ddof=1):.2f}s)')
axes1[1].set_title('Ajuste servicio en boleteria', fontweight='bold')
axes1[1].set_xlabel('Segundos (s)')
axes1[1].set_ylabel('Densidad de probabilidad')
axes1[1].legend()
axes1[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig('ajuste_distribuciones_obelisco.png', dpi=300)

# grafico 2 comparacion de escenarios simulados en promodel
fig2, axes2 = plt.subplots(1, 3, figsize=(14, 4.5))
escenarios = ['Base\n(2 Bol / 20% Tarjeta)', 'Escenario 1\n(2 Bol / 50% Tarjeta)', 'Escenario 2\n(3 Bol / 20% Tarjeta)']
colores = ['#d9534f', '#2ca02c', '#1f77b4']

b1 = axes2[0].bar(escenarios, [sys_base.mean(), sys_esc1.mean(), sys_esc2.mean()], color=colores, width=0.5)
axes2[0].set_title('Tiempo total en sistema (s)', fontweight='bold')
axes2[0].set_ylabel('Segundos (s)')
axes2[0].grid(axis='y', linestyle='--', alpha=0.4)
for bar in b1:
    axes2[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 8, f'{bar.get_height():.1f}s', ha='center', fontweight='bold', fontsize=9)
axes2[0].set_ylim(0, 540)

b2 = axes2[1].bar(escenarios, [wait_base.mean(), wait_esc1.mean(), wait_esc2.mean()], color=colores, width=0.5)
axes2[1].set_title('Tiempo total de espera (s)', fontweight='bold')
axes2[1].set_ylabel('Segundos (s)')
axes2[1].grid(axis='y', linestyle='--', alpha=0.4)
for bar in b2:
    axes2[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5, f'{bar.get_height():.1f}s', ha='center', fontweight='bold', fontsize=9)
axes2[1].set_ylim(0, 290)

b3 = axes2[2].bar(escenarios, [103.44, 10.12, 16.01], color=colores, width=0.5)
axes2[2].set_title('Cola promedio en boleteria', fontweight='bold')
axes2[2].set_ylabel('Pasajeros en fila')
axes2[2].grid(axis='y', linestyle='--', alpha=0.4)
for bar in b3:
    axes2[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, f'{bar.get_height():.1f} pax', ha='center', fontweight='bold', fontsize=9)
axes2[2].set_ylim(0, 120)

plt.tight_layout()
plt.savefig('comparacion_escenarios_obelisco.png', dpi=300)
plt.show()