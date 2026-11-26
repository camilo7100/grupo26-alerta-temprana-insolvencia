# Dibuja la RBS del proyecto (niveles 0 a 2) con el número de riesgos y el RPN máximo de cada rama, después de corregir
# la detección de los riesgos 1.2.3 y 1.2.4 (sin controles sistemáticos: detección 9, según la escala del curso).
# Dos filas de cuatro factores para que la letra se lea a ancho de página.
# Uso: python -I scripts/anteproyecto_rbs.py  (desde datos/). Escribe docs/anteproyecto/figuras/a05_rbs.png
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

if os.path.basename(os.getcwd()) == 'scripts':
    os.chdir('..')
# RPN de los 26 riesgos de nivel 3 (AMEF del proyecto, con la corrección de 1.2.3 y 1.2.4)
RPN = {'1.1.1': 540, '1.1.2': 560, '1.2.1': 180, '1.2.2': 210, '1.2.3': 378, '1.2.4': 378, '1.3.1': 192, '1.3.2': 210,
       '1.3.3': 96, '2.1.1': 504, '2.1.2': 504, '2.2.1': 240, '2.2.2': 280, '2.2.3': 210, '3.1.1': 576, '3.2.1': 210,
       '3.2.2': 126, '4.1.1': 210, '4.1.2': 90, '5.1.1': 280, '5.1.2': 120, '6.1.1': 36, '6.1.2': 72, '7.1.1': 84,
       '7.2.1': 210, '8.1.1': 189}
N1 = {'1': 'Datos', '2': 'Calidad', '3': 'Entregables', '4': 'Tiempo', '5': 'Gente', '6': 'Costos y tecnología',
      '7': 'Contrato y legal', '8': 'Entorno'}
N2 = {'1.1': 'Definición de la variable objetivo', '1.2': 'Cobertura y delimitación', '1.3': 'Disponibilidad y formato',
      '2.1': 'Validez de la evaluación', '2.2': 'Desempeño y robustez', '3.1': 'Valor de negocio', '3.2': 'Adopción por el usuario',
      '4.1': 'Retrasos', '5.1': 'Perfiles y disponibilidad', '6.1': 'Herramientas', '7.1': 'Licencias y datos',
      '7.2': 'Alcance', '8.1': 'Regulación y uso bancario'}


def color(rpn):
    return '#c00000' if rpn >= 500 else ('#e6a700' if rpn >= 125 else '#2e8b3d')


fig, ax = plt.subplots(figsize=(8.2, 7.2)); ax.set_xlim(0, 8.2); ax.set_ylim(0.75, 7.2); ax.axis('off')


def caja(x, y, w, h, texto, borde='#333333', negrita=False, tam=9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02', fc='white', ec=borde, lw=1.6))
    ax.text(x + w / 2, y + h / 2, texto, ha='center', va='center', fontsize=tam, fontweight='bold' if negrita else 'normal',
            wrap=True)


caja(0.6, 6.7, 7.0, 0.4, 'Nivel 0. Alerta temprana de insolvencia en la cadena de valor inmobiliaria', negrita=True, tam=10)
for i, (k, nom) in enumerate(N1.items()):
    col, fila = i % 4, i // 4
    x = 0.1 + col * 2.05; ytop = 6.0 - fila * 3.15
    caja(x, ytop, 1.85, 0.42, f'{k}. {nom}', negrita=True, tam=9)
    hijos = [c for c in N2 if c.split('.')[0] == k]
    for j, c in enumerate(hijos):
        riesgos = [r for r in RPN if r.startswith(c + '.')]
        mx = max(RPN[r] for r in riesgos)
        y = ytop - 0.75 - j * 0.85
        ax.plot([x + 0.1, x + 0.1], [ytop, y + 0.25], color='#999999', lw=1)
        caja(x + 0.2, y, 1.6, 0.45, N2[c].replace(' de la ', ' de la\n') if len(N2[c]) > 22 else N2[c], borde=color(mx), tam=8)
        ax.text(x + 1.0, y - 0.13, f'{len(riesgos)} riesgo{"s" if len(riesgos) > 1 else ""} · RPN máx. {mx}',
                ha='center', va='center', fontsize=7.5, color='#333333')
for k, (txt, c) in enumerate([('RPN máximo alto (500 o más)', '#c00000'), ('Medio (125 a 499)', '#e6a700'),
                              ('Bajo (10 a 124)', '#2e8b3d')]):
    ax.add_patch(FancyBboxPatch((0.15 + k * 2.7, 0.85), 0.3, 0.16, boxstyle='round,pad=0.01', fc='white', ec=c, lw=1.6))
    ax.text(0.55 + k * 2.7, 0.93, txt, va='center', fontsize=8)
plt.tight_layout()
plt.savefig('../docs/anteproyecto/figuras/a05_rbs.png', dpi=170, bbox_inches='tight')
print('RBS lista')
