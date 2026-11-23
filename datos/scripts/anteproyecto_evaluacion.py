# Evaluación del anteproyecto (Guía 5): validación sin fuga, modelos de referencia, punto de operación, métricas de
# negocio (M1), insumos de monitoreo y control y evaluación financiera.
#
# Responde a la retroalimentación de la Guía 4 (los percentiles de recorte y las medianas de imputación se calculaban con
# todo el panel) y a las tareas que la propia Guía 4 dejó abiertas: Z'' de Altman y O-score de Ohlson como línea base,
# meta de alertas por evento, M1 con supuestos de exposición y explicación de los años débiles (2020 y 2024).
#
# Uso (desde la carpeta datos/, con los crudos ya descargados según LEEME_DATOS.md):
#     python -I scripts/anteproyecto_evaluacion.py
# Escribe las tablas en docs/anteproyecto/tablas/ y las figuras en docs/anteproyecto/figuras/ (unos 3 minutos).
import glob, os, re, sys, warnings
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss

warnings.filterwarnings('ignore')
sys.stdout.reconfigure(encoding='utf-8')
if os.path.basename(os.getcwd()) == 'scripts':
    os.chdir('..')
TAB, FIG = '../docs/anteproyecto/tablas', '../docs/anteproyecto/figuras'
os.makedirs(TAB, exist_ok=True); os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({'figure.dpi': 110, 'font.size': 9, 'axes.spines.top': False, 'axes.spines.right': False})
RNG = np.random.default_rng(26)


def guardar_tabla(df, nombre, index=False):
    # utf-8-sig para que Excel abra bien las tildes
    df.to_csv(f'{TAB}/{nombre}.csv', index=index, encoding='utf-8-sig')


def guardar_fig(nombre):
    plt.tight_layout(); plt.savefig(f'{FIG}/{nombre}.png', dpi=170, bbox_inches='tight'); plt.close()


# ---------------------------------------------------------------------------------------------------------------------
# 1. Panel de la cadena de valor inmobiliaria: mismos pasos 0 a 6 de guia4_entendimiento.ipynb, SIN recortar ni imputar.
#    El recorte y la imputación se hacen después, dentro de cada ventana de entrenamiento.
# ---------------------------------------------------------------------------------------------------------------------
RENOMBRAR = {'ACTIVOS': 'ACTIVO', 'PASIVOS': 'PASIVO', 'CATEGORÍA SS': 'CATEGORIA', 'MAROCSECTOR': 'MACROSECTOR',
             'AÑO_DE_APERTURA/CELEBRACIÓN': 'ANIO_APERTURA', 'AÑO_DE_APERTURA_CELEBRACION': 'ANIO_APERTURA',
             'AÑO_DE_APERTURA': 'ANIO_APERTURA', 'FECHA AUTO ADMISION': 'FECHA_AUTO_ADMISION'}
MESES = {'ENERO': 1, 'FEBRERO': 2, 'MARZO': 3, 'MAR': 3, 'ABRIL': 4, 'MAYO': 5, 'JUNIO': 6, 'JUN': 6, 'JULIO': 7,
         'AGOSTO': 8, 'SEPTIEMBRE': 9, 'SEP': 9, 'OCTUBRE': 10, 'NOVIEMBRE': 11, 'DICIEMBRE': 12, 'DIC': 12}
EXCLUIR = ('Base-Insolvencia.xlsx', 'Base-datos-insolvencia-2022-trimestre-1.xlsx',
           'Base-Soporte-Insolvencia-2026-CORTE-NOVIEMBRE.xlsx')


def fecha_corte(nombre):
    n = nombre.upper().replace('_', '-')
    anio = int(re.search(r'20\d\d', n).group())
    mes = next((v for k, v in sorted(MESES.items(), key=lambda kv: -len(kv[0]))
                if re.search(rf'(?<![A-Z]){k}(?![A-Z])', n)), None)
    return pd.Timestamp(anio, mes, 1)


partes = []
for f in sorted(glob.glob('crudos/bases_insolvencia/*.xlsx')):
    nombre = os.path.basename(f)
    if nombre in EXCLUIR:
        continue
    d = pd.read_excel(f)
    d.columns = [str(c).replace('�', '').strip() for c in d.columns]
    d = d.rename(columns=RENOMBRAR)
    d['CORTE'] = fecha_corte(nombre)
    partes.append(d)
ins = pd.concat(partes, ignore_index=True)
ins['nit_i'] = pd.to_numeric(ins['NIT'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
ins['anio_ap'] = pd.to_numeric(ins['ANIO_APERTURA'], errors='coerce')
ins['f_adm'] = pd.to_datetime(ins['FECHA_AUTO_ADMISION'], errors='coerce', dayfirst=True, format='mixed')
ev = (ins.dropna(subset=['nit_i']).groupby('nit_i')
      .agg(anio_ap=('anio_ap', 'min'), f_adm=('f_adm', 'min'), PROCESO=('PROCESO', 'last'), CIIU_ins=('CIIU', 'last')))
ev['anio_ev'] = ev['f_adm'].dt.year.fillna(ev['anio_ap'])
ev['con_fecha_adm'] = ev['f_adm'].notna()
print(f'Insolvencia: {ins.CORTE.nunique()} cortes, {len(ev):,} empresas')


def leer(prefijo):
    fr = [pd.read_parquet(f) for f in sorted(glob.glob(f'crudos/{prefijo}_*.parquet'))]
    d = pd.concat([x for x in fr if len(x)], ignore_index=True)
    d['anio'] = pd.to_datetime(d['fecha_corte']).dt.year
    d['valor'] = pd.to_numeric(d['valor'], errors='coerce')
    d['concepto'] = (d['concepto'].str.replace('p�rdida', 'pérdida', regex=False)
                     .str.replace('operaci�n', 'operación', regex=False)
                     .str.replace('administraci�n', 'administración', regex=False))
    d['nit_i'] = pd.to_numeric(d['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
    d = d.sort_values('numero_radicado').drop_duplicates(['nit_i', 'anio', 'concepto'], keep='last')
    return d.pivot_table(index=['nit_i', 'anio'], columns='concepto', values='valor', aggfunc='first')


p = leer('supersociedades_niif_balance').join(leer('supersociedades_niif_resultados'), how='left').reset_index()
# Utilidad neta del año anterior (la necesita el O-score de Ohlson); se toma antes de filtrar años
p = p.sort_values(['nit_i', 'anio'])
p['ni_prev'] = p.groupby('nit_i')['Ganancia (pérdida)'].shift(1).where(p.groupby('nit_i')['anio'].diff() == 1)

NUCLEO = ('41', '42', '43', '68')
PROVEEDORES = ('0811', '0812', '1630', '2391', '2392', '2393', '2394', '2395', '2396', '2399', '2410', '2511', '4663',
               '4752', '7110', '7730')


def grupo(c4):
    if not isinstance(c4, str): return None
    if c4[:2] in NUCLEO: return 'Núcleo'
    if c4 in PROVEEDORES: return 'Proveedores'
    return None


car = pd.read_parquet('crudos/supersociedades_caratula_conceptos_clave.parquet')
car['anio'] = pd.to_datetime(car['fecha_corte']).dt.year
car['nit_i'] = pd.to_numeric(car['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
ciiu = (car[car['concepto'].str.contains('CIIU', na=False)].sort_values('anio')
        .groupby('nit_i')['valor'].last().astype(str).str.extract(r'(\d{4})')[0])
ciiu = ciiu.combine_first(ev['CIIU_ins'].astype(str).str.extract(r'(\d{3,4})')[0].str.zfill(4))
p['ciiu4'] = p['nit_i'].map(ciiu)
p['grupo'] = p['ciiu4'].map(grupo)
p = p[p['grupo'].notna() & p['anio'].between(2018, 2024)].copy()
p = p[p['Total de activos'] > 0].copy()

g = lambda c: p[c] if c in p else pd.Series(np.nan, index=p.index)
A = p['Total de activos']
PC = g('Pasivos corrientes totales')
AC = g('Activos corrientes totales')
TL = g('Total pasivos')
NI = g('Ganancia (pérdida)')
EBIT = g('Ganancia (pérdida) por actividades de operación')   # utilidad operativa como aproximación del EBIT
p['lev'] = TL / A
p['liq'] = AC / PC.where(PC > 0)
p['efect'] = g('Efectivo y equivalentes al efectivo') / A
p['ga'] = g('Ganancias acumuladas') / A
p['deuda_fin'] = g('Otros pasivos financieros corrientes').fillna(0) + g('Otros pasivos financieros no corrientes').fillna(0)
p['df'] = p['deuda_fin'] / A
p['lA'] = np.log(A)
p['roa'] = NI / A
p['margen_op'] = EBIT / g('Ingresos de actividades ordinarias').where(g('Ingresos de actividades ordinarias') > 0)
p['cob_int'] = EBIT / g('Costos financieros').where(g('Costos financieros') > 0)

# Línea base 1: Z'' de Altman (1995), versión para empresas no manufactureras y mercados emergentes.
# Más bajo = más riesgo; se usa -Z'' como puntaje de riesgo.
x1, x2, x3 = (AC - PC) / A, g('Ganancias acumuladas') / A, EBIT / A
x4 = g('Patrimonio total') / TL.where(TL > 0)
p['z_altman'] = 3.25 + 6.56 * x1 + 3.26 * x2 + 6.72 * x3 + 1.05 * x4
# Línea base 2: O-score de Ohlson (1980) con sus coeficientes originales. Más alto = más riesgo.
# Aproximaciones declaradas: el tamaño usa el log de los activos sin deflactar (no cambia el orden dentro de un año) y
# los fondos de operación (FFO) se aproximan con la utilidad operativa, porque el portal no trae el flujo de efectivo.
chin = (NI - p['ni_prev']) / (NI.abs() + p['ni_prev'].abs()).where((NI.abs() + p['ni_prev'].abs()) > 0)
p['o_ohlson'] = (-1.32 - 0.407 * np.log(A) + 6.03 * TL / A - 1.43 * (AC - PC) / A + 0.0757 * PC / AC.where(AC > 0)
                 - 1.72 * (TL > A).astype(int) - 2.37 * NI / A - 1.83 * EBIT / TL.where(TL > 0)
                 + 0.285 * ((NI < 0) & (p['ni_prev'] < 0)).astype(int) - 0.521 * chin.fillna(0))

p = p.join(ev[['anio_ev', 'con_fecha_adm']], on='nit_i')
p['y'] = (p['anio_ev'] == p['anio'] + 1).astype(int)
F_BASE = ['lev', 'liq', 'efect', 'ga', 'df', 'lA', 'roa']
F = F_BASE + ['margen_op', 'cob_int']
for c in F + ['z_altman', 'o_ohlson']:
    p[c] = p[c].replace([np.inf, -np.inf], np.nan)
# Pasos 9 y 10 de la limpieza: son reglas por fila (no usan estadísticas del panel), así que no filtran información
p = p.dropna(subset=F_BASE)
p = p[~(p['anio_ev'].notna() & (p['anio'] >= p['anio_ev']))].copy()
print(f'Panel: {len(p):,} empresa-año, {p.nit_i.nunique():,} empresas, {p.y.sum()} eventos (2018-2024)')


# ---------------------------------------------------------------------------------------------------------------------
# 2. Preparación dentro de cada ventana: percentiles y medianas SOLO con los años de entrenamiento
# ---------------------------------------------------------------------------------------------------------------------
def preparar(tr, te, con_fuga=False):
    """Recorta a p1-p99 e imputa margen y cobertura con la mediana + indicador.
    Sin fuga: límites y medianas salen del entrenamiento y se aplican igual a la prueba.
    con_fuga=True reproduce el procedimiento de la Guía 4 (estadísticas de todo el panel) para medir la diferencia."""
    tr, te = tr.copy(), te.copy()
    ref = p if con_fuga else tr
    for c in F:
        lo, hi = ref[c].quantile([.01, .99])
        tr[c], te[c] = tr[c].clip(lo, hi), te[c].clip(lo, hi)
    for c in ['margen_op', 'cob_int']:
        med = ref[c].clip(*ref[c].quantile([.01, .99])).median()
        for d in (tr, te):
            d[c + '_falta'] = d[c].isna().astype(int); d[c] = d[c].fillna(med)
    return tr, te


FM = F + ['margen_op_falta', 'cob_int_falta']


def logistica():
    return make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=2000, class_weight='balanced'))


def arboles():
    return HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=300, class_weight='balanced',
                                          random_state=0)


def metricas(y, s, deuda, frac=0.10):
    """Métricas de una lista que revisa la fracción `frac` más riesgosa."""
    y, s, deuda = np.asarray(y), np.asarray(s), np.asarray(deuda)
    k = int(round(frac * len(y))); o = np.argsort(-s)
    cap = y[o[:k]].sum()
    deuda_ev = deuda[y == 1].sum()
    return {'AUC': roc_auc_score(y, s), 'AUC_PR': average_precision_score(y, s),
            'captura': cap / y.sum(), 'alertas': k, 'eventos_capturados': int(cap),
            'alertas_por_evento': k / cap if cap else np.nan,
            'deuda_en_riesgo_anticipada': deuda[o[:k]][y[o[:k]] == 1].sum() / deuda_ev if deuda_ev > 0 else np.nan}


# ---------------------------------------------------------------------------------------------------------------------
# 3. Origen móvil 2020-2024: se entrena con todos los años anteriores y se prueba en el siguiente
# ---------------------------------------------------------------------------------------------------------------------
filas, puntajes = [], []
for t in range(2020, 2025):
    tr0, te0 = p[p.anio < t], p[p.anio == t]
    tr, te = preparar(tr0, te0)
    trf, tef = preparar(tr0, te0, con_fuga=True)
    m_log = logistica().fit(tr[FM], tr['y'])
    m_fuga = logistica().fit(trf[FM], trf['y'])
    m_arb = arboles().fit(tr[FM], tr['y'])
    s = {'Logística (propuesto)': m_log.predict_proba(te[FM])[:, 1],
         'Árboles potenciados (retador)': m_arb.predict_proba(te[FM])[:, 1],
         "Z'' de Altman (línea base)": -te['z_altman'].fillna(te['z_altman'].median()).values,
         'O-score de Ohlson (línea base)': te['o_ohlson'].fillna(te['o_ohlson'].median()).values,
         'Regla de apalancamiento (línea base)': te['lev'].values,
         'Logística con fuga (Guía 4)': m_fuga.predict_proba(tef[FM])[:, 1]}
    # Calibración: los modelos se entrenan con pesos balanceados (eventos raros), así que su "probabilidad" sirve para
    # ordenar pero no es una probabilidad real. Se recalibra con Platt (logística sobre el logit del puntaje), ajustada
    # en el entrenamiento, y se mide en la prueba el Brier y la pendiente de calibración (ideal: 1).
    calib = {}
    for nom, mod in [('Logística (propuesto)', m_log), ('Árboles potenciados (retador)', m_arb)]:
        lg_tr = np.log(np.clip(mod.predict_proba(tr[FM])[:, 1], 1e-6, 1 - 1e-6))[:, None]
        lg_te = np.log(np.clip(mod.predict_proba(te[FM])[:, 1], 1e-6, 1 - 1e-6))[:, None]
        cal = LogisticRegression(C=1e6, max_iter=1000).fit(lg_tr, tr['y'])
        pr = cal.predict_proba(lg_te)[:, 1]
        logit_pr = np.log(pr / (1 - pr))[:, None]
        pend = LogisticRegression(C=1e6, max_iter=1000).fit(logit_pr, te['y']).coef_[0][0]
        calib[nom] = (brier_score_loss(te['y'], pr), pend, pr.sum())
    for modelo, sc in s.items():
        r = metricas(te['y'], sc, te['deuda_fin'])
        r.update({'anio_prueba': t, 'modelo': modelo, 'empresas': len(te), 'eventos': int(te['y'].sum()),
                  'eventos_entrenamiento': int(tr['y'].sum()), 'filas_entrenamiento': len(tr)})
        if modelo in calib:
            r['brier_calibrado'], r['pendiente_calibracion'], r['eventos_esperados'] = calib[modelo]
            r['brier_tasa_base'] = brier_score_loss(te['y'], np.full(len(te), tr['y'].mean()))
        filas.append(r)
    puntajes.append(te[['nit_i', 'anio', 'y', 'deuda_fin', 'grupo', 'ciiu4', 'con_fecha_adm', 'lev']]
                    .assign(score=s['Logística (propuesto)'], score_arb=s['Árboles potenciados (retador)']))
res = pd.DataFrame(filas)
sc = pd.concat(puntajes, ignore_index=True)
print('Origen móvil terminado')

# 3.1 Comparación de modelos: promedio ponderado por eventos (como en la Guía 4) e intervalos bootstrap por año
orden = ['Logística (propuesto)', 'Árboles potenciados (retador)', 'O-score de Ohlson (línea base)',
         "Z'' de Altman (línea base)", 'Regla de apalancamiento (línea base)', 'Logística con fuga (Guía 4)']
pond = lambda d, c: np.average(d[c], weights=d['eventos'])
comp = pd.DataFrame([{'modelo': m,
                      'AUC': pond(res[res.modelo == m], 'AUC'),
                      'AUC_PR': pond(res[res.modelo == m], 'AUC_PR'),
                      'captura_10%': res[res.modelo == m]['eventos_capturados'].sum() / res[res.modelo == m]['eventos'].sum(),
                      'alertas_por_evento': res[res.modelo == m]['alertas'].sum() / res[res.modelo == m]['eventos_capturados'].sum(),
                      # Mediana de los años: la deuda de un año puede depender de una sola empresa muy grande
                      'deuda_en_riesgo_anticipada_mediana': res[res.modelo == m]['deuda_en_riesgo_anticipada'].median()}
                     for m in orden])


def bootstrap(col_score, B=400):
    """Intervalo de confianza del 95 % remuestreando empresas-año dentro de cada año de prueba."""
    aucs, caps = [], []
    grupos = [d for _, d in sc.groupby('anio')]
    for _ in range(B):
        a_w, c_n, e_n = [], 0, 0
        for d in grupos:
            b = d.iloc[RNG.integers(0, len(d), len(d))]
            if b['y'].sum() == 0: continue
            a_w.append((roc_auc_score(b['y'], b[col_score]), b['y'].sum()))
            k = int(round(.1 * len(b))); o = np.argsort(-b[col_score].values)
            c_n += b['y'].values[o[:k]].sum(); e_n += b['y'].sum()
        aucs.append(np.average([a for a, _ in a_w], weights=[w for _, w in a_w])); caps.append(c_n / e_n)
    return np.percentile(aucs, [2.5, 97.5]), np.percentile(caps, [2.5, 97.5])


ic_auc, ic_cap = bootstrap('score')
ic_auc_a, ic_cap_a = bootstrap('score_arb')
comp['IC95_AUC'] = ''
comp['IC95_captura'] = ''
comp.loc[comp.modelo == 'Logística (propuesto)', ['IC95_AUC', 'IC95_captura']] = [
    f'{ic_auc[0]:.3f}-{ic_auc[1]:.3f}', f'{ic_cap[0] * 100:.1f}-{ic_cap[1] * 100:.1f} %']
comp.loc[comp.modelo == 'Árboles potenciados (retador)', ['IC95_AUC', 'IC95_captura']] = [
    f'{ic_auc_a[0]:.3f}-{ic_auc_a[1]:.3f}', f'{ic_cap_a[0] * 100:.1f}-{ic_cap_a[1] * 100:.1f} %']
guardar_tabla(comp.round(3), 'a01_comparacion_modelos')
guardar_tabla(res[['anio_prueba', 'modelo', 'empresas', 'eventos', 'filas_entrenamiento', 'eventos_entrenamiento', 'AUC',
                   'AUC_PR', 'captura', 'alertas_por_evento', 'deuda_en_riesgo_anticipada', 'brier_calibrado',
                   'brier_tasa_base', 'pendiente_calibracion', 'eventos_esperados']].round(4),
              'a02_resultados_por_anio')
cal_tab = (res.dropna(subset=['brier_calibrado']).groupby('modelo')
           .agg(brier_calibrado=('brier_calibrado', 'mean'), brier_tasa_base=('brier_tasa_base', 'mean'),
                pendiente_media=('pendiente_calibracion', 'mean'), eventos_esperados=('eventos_esperados', 'sum'),
                eventos_observados=('eventos', 'sum')).round(4))
guardar_tabla(cal_tab, 'a10_calibracion', index=True)
print(cal_tab.to_string())
print(comp.round(3).to_string(index=False))

# Figura: AUC y captura por año de los modelos principales
fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
colores = {'Logística (propuesto)': '#1f4e79', 'Árboles potenciados (retador)': '#5b9bd5',
           'O-score de Ohlson (línea base)': '#c55a11', "Z'' de Altman (línea base)": '#a5a5a5',
           'Regla de apalancamiento (línea base)': '#7f7f7f'}
for m, c in colores.items():
    d = res[res.modelo == m]
    axs[0].plot(d['anio_prueba'], d['AUC'], marker='o', color=c, label=m)
    axs[1].plot(d['anio_prueba'], d['captura'] * 100, marker='o', color=c, label=m)
axs[0].set_title('AUC por año de prueba'); axs[0].set_ylim(0.5, 0.95)
axs[1].set_title('Insolvencias capturadas en el 10 % revisado (%)'); axs[1].axhline(45, color='k', lw=0.8, ls='--')
axs[1].text(2020, 46, 'Meta: 45 %', fontsize=8)
for ax in axs: ax.set_xticks(range(2020, 2025))
handles, labels = axs[0].get_legend_handles_labels()
fig.legend(handles, labels, loc='lower center', ncol=3, fontsize=7, frameon=False, bbox_to_anchor=(0.5, -0.08))
guardar_fig('a01_modelos_por_anio')

# ---------------------------------------------------------------------------------------------------------------------
# 4. Punto de operación: tamaño de la lista frente a captura y alertas por evento (meta de la Guía 2: <= 32)
# ---------------------------------------------------------------------------------------------------------------------
op = []
for frac in [0.025, 0.05, 0.075, 0.10, 0.125, 0.15, 0.20]:
    for col, nom in [('score', 'Logística (propuesto)'), ('score_arb', 'Árboles potenciados (retador)')]:
        tot_k = tot_cap = tot_ev = 0; deu_cap = deu_ev = 0
        for _, d in sc.groupby('anio'):
            k = int(round(frac * len(d))); o = np.argsort(-d[col].values)
            yy = d['y'].values; dd = d['deuda_fin'].values
            tot_k += k; tot_cap += yy[o[:k]].sum(); tot_ev += yy.sum()
            deu_cap += dd[o[:k]][yy[o[:k]] == 1].sum(); deu_ev += dd[yy == 1].sum()
        op.append({'modelo': nom, 'lista_%': frac * 100, 'alertas_por_anio': tot_k / 5, 'captura_%': tot_cap / tot_ev * 100,
                   'alertas_por_evento': tot_k / tot_cap, 'deuda_en_riesgo_anticipada_%': deu_cap / deu_ev * 100,
                   'precision_%': tot_cap / tot_k * 100})
op = pd.DataFrame(op).round(1)
guardar_tabla(op, 'a03_punto_de_operacion')
print(op.to_string(index=False))
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for nom, c in [('Logística (propuesto)', '#1f4e79'), ('Árboles potenciados (retador)', '#5b9bd5')]:
    d = op[op.modelo == nom]
    ax.plot(d['alertas_por_evento'], d['captura_%'], marker='o', color=c, label=nom)
    for _, r in d.iterrows():
        ax.annotate(f"{r['lista_%']:g} %", (r['alertas_por_evento'], r['captura_%']), fontsize=7,
                    xytext=(3, -9), textcoords='offset points')
ax.axvline(32, color='k', lw=0.8, ls='--'); ax.axhline(45, color='k', lw=0.8, ls=':')
ax.set_xlabel('Alertas revisadas por cada insolvencia capturada'); ax.set_ylabel('Insolvencias capturadas (%)')
ax.set_title('Punto de operación según el tamaño de la lista (2020-2024)'); ax.legend(fontsize=7, frameon=False)
guardar_fig('a02_punto_de_operacion')

# ---------------------------------------------------------------------------------------------------------------------
# 5. Diagnóstico de los años débiles (2020 y 2024)
# ---------------------------------------------------------------------------------------------------------------------
def psi(esperado, actual, n=10):
    """Índice de estabilidad poblacional entre dos distribuciones de puntaje (deciles del esperado)."""
    cortes = np.unique(np.quantile(esperado, np.linspace(0, 1, n + 1)))
    cortes[0], cortes[-1] = -np.inf, np.inf
    e = np.histogram(esperado, cortes)[0] / len(esperado); a = np.histogram(actual, cortes)[0] / len(actual)
    e, a = np.clip(e, 1e-4, None), np.clip(a, 1e-4, None)
    return float(np.sum((a - e) * np.log(a / e)))


diag = []
for t in range(2020, 2025):
    tr0, te0 = p[p.anio < t], p[p.anio == t]
    tr, te = preparar(tr0, te0)
    m = logistica().fit(tr[FM], tr['y'])
    s_tr, s_te = m.predict_proba(tr[FM])[:, 1], m.predict_proba(te[FM])[:, 1]
    ev_t = te[te.y == 1]
    diag.append({'anio_prueba': t, 'anio_evento': t + 1, 'eventos': len(ev_t), 'tasa_evento_%': te['y'].mean() * 100,
                 'eventos_entrenamiento': int(tr['y'].sum()),
                 'apalancamiento_mediano_eventos': ev_t['lev'].median(),
                 'roa_mediano_eventos': ev_t['roa'].median(),
                 'eventos_con_fecha_admision_%': ev_t['con_fecha_adm'].mean() * 100,
                 'eventos_proveedores_%': (ev_t['grupo'] == 'Proveedores').mean() * 100,
                 'PSI_puntaje_vs_entrenamiento': psi(s_tr, s_te)})
diag = pd.DataFrame(diag).round(3)
guardar_tabla(diag, 'a04_diagnostico_por_anio')
print(diag.to_string(index=False))

# ---------------------------------------------------------------------------------------------------------------------
# 6. Insumos de monitoreo y control: límites de control con la historia estable (2021-2023) y carta p de la captura
# ---------------------------------------------------------------------------------------------------------------------
lg = res[res.modelo == 'Logística (propuesto)'].set_index('anio_prueba')
base = lg.loc[2021:2023]
p_bar = base['eventos_capturados'].sum() / base['eventos'].sum()
auc_bar, auc_sd = base['AUC'].mean(), res[res.modelo == 'Logística (propuesto)']['AUC'].std()
ctrl = []
for t, r in lg.iterrows():
    n = r['eventos']; sd = np.sqrt(p_bar * (1 - p_bar) / n)
    ctrl.append({'anio': t, 'eventos': n, 'captura_%': r['captura'] * 100, 'LC_%': p_bar * 100,
                 'LIC_2sigma_%': max(0, p_bar - 2 * sd) * 100, 'LIC_3sigma_%': max(0, p_bar - 3 * sd) * 100,
                 'AUC': r['AUC'], 'estado': 'Dentro de control' if r['captura'] >= p_bar - 2 * sd else 'Revisar (bajo 2 sigma)'})
ctrl = pd.DataFrame(ctrl).round(3)
guardar_tabla(ctrl, 'a05_limites_de_control')
print(ctrl.to_string(index=False))
fig, ax = plt.subplots(figsize=(6.4, 3.4))
ax.plot(ctrl['anio'], ctrl['captura_%'], marker='o', color='#1f4e79', label='Captura observada')
ax.plot(ctrl['anio'], ctrl['LC_%'], color='k', lw=0.9, label='Línea central (2021-2023)')
ax.plot(ctrl['anio'], ctrl['LIC_2sigma_%'], color='#c55a11', lw=0.9, ls='--', label='Límite de alerta (2 sigma)')
ax.plot(ctrl['anio'], ctrl['LIC_3sigma_%'], color='#c00000', lw=0.9, ls=':', label='Límite de acción (3 sigma)')
ax.set_xticks(ctrl['anio']); ax.set_ylabel('Insolvencias capturadas en el 10 % (%)')
ax.set_title('Carta de control p de la captura (retroprueba 2020-2024)')
ax.legend(fontsize=7, frameon=False, loc='upper center', bbox_to_anchor=(0.5, -0.1), ncol=2)
guardar_fig('a03_carta_control_captura')

# ---------------------------------------------------------------------------------------------------------------------
# 7. M1, deuda en riesgo, y evaluación financiera para el banco de referencia (supuestos explícitos)
#    Exposición: deuda financiera reportada en los NIIF (miles de pesos) por la participación del banco en la cartera.
# ---------------------------------------------------------------------------------------------------------------------
SUP = {'participacion_banco': 0.12,       # participación de un banco grande en la cartera comercial (supuesto)
       'pdi': 0.45,                       # pérdida dado el incumplimiento (rango 30-60 %; Doing Business sugiere ~31 %)
       'fraccion_mitigable': 0.20,        # parte de la pérdida que se evita al actuar con un año de anticipación (10-30 %)
       'adopcion': 0.75,                  # parte de las alertas sobre las que el comité actúa de verdad
       'horas_por_revision': 6, 'costo_hora': 60_000,
       'costo_falsa_alarma': 5_000_000,   # margen perdido por cupos reducidos o garantías pedidas sin necesidad
       'inversion_inicial': 380_000_000,  # construcción, integración, validación y capacitación inicial (pesos)
       'costo_anual_operacion': 150_000_000,  # analista, datos, cómputo, recalibración y monitoreo
       'tasa_descuento': 0.13, 'anios': 5}
lista = 0.10


def deuda_lista(d, col):
    """Deuda financiera (pesos) de las empresas con evento que quedan dentro de la lista del 10 %."""
    k = int(round(lista * len(d))); o = np.argsort(-d[col].values)
    yy, dd = d['y'].values, d['deuda_fin'].values * 1000          # miles de pesos -> pesos
    return dd[o[:k]][yy[o[:k]] == 1].sum(), k, int(yy[o[:k]].sum())


# M1 por año. El beneficio que se le atribuye al proyecto es INCREMENTAL: lo que la lista anticipa por encima de la regla
# de apalancamiento, que hace las veces del proceso actual del banco (seguimiento de estados financieros anuales).
sc['score_regla'] = sc['lev']
anual = []
for t, d in sc.groupby('anio'):
    dev = d.loc[d.y == 1, 'deuda_fin'].sum() * 1000
    mayor = d.loc[d.y == 1, 'deuda_fin'].max() * 1000
    dl, k, cap = deuda_lista(d, 'score'); dr, _, _ = deuda_lista(d, 'score_regla'); da, _, _ = deuda_lista(d, 'score_arb')
    anual.append({'anio': t, 'eventos': int(d.y.sum()), 'deuda_eventos_bn': dev / 1e12,
                  'mayor_caso_%_de_la_deuda': mayor / dev * 100,
                  'M1_logistica_%': dl / dev * 100, 'M1_arboles_%': da / dev * 100, 'M1_regla_%': dr / dev * 100,
                  'incremental_logistica_bn': (dl - dr) / 1e12, 'incremental_arboles_bn': (da - dr) / 1e12,
                  'alertas_cadena': k, 'falsas_alarmas_cadena': k - cap})
anual = pd.DataFrame(anual)
# Base: 2021-2024 con el candidato principal (árboles potenciados, el único que cumple las tres metas). 2020 se deja como
# sensibilidad porque una sola obra civil concentra el 92 % de la deuda de ese año; la logística, como alternativa.
estable = anual[anual.anio >= 2021]
deuda_inc = estable['incremental_arboles_bn'].mean() * 1e12
deuda_inc_log = estable['incremental_logistica_bn'].mean() * 1e12
deuda_inc_con2020 = anual['incremental_arboles_bn'].mean() * 1e12
alertas = anual['alertas_cadena'].mean()
falsas = anual['falsas_alarmas_cadena'].mean()


def flujo(sup, deuda=None):
    deuda = deuda_inc if deuda is None else deuda
    beneficio = deuda * sup['participacion_banco'] * sup['pdi'] * sup['fraccion_mitigable'] * sup['adopcion']
    costo_rev = alertas * sup['participacion_banco'] * sup['horas_por_revision'] * sup['costo_hora']
    costo_rev += falsas * sup['participacion_banco'] * sup['adopcion'] * sup['costo_falsa_alarma']
    neto = beneficio - costo_rev - sup['costo_anual_operacion']
    # Año 1: integración, modo sombra y piloto (la lista no cambia decisiones todavía): solo hay costo de operación.
    # Años 2 a 5: operación plena con beneficio.
    f = np.array([-sup['inversion_inicial'], -sup['costo_anual_operacion']] + [neto] * (sup['anios'] - 1), dtype=float)
    d = np.array([(1 + sup['tasa_descuento']) ** -i for i in range(len(f))])
    vpn = float((f * d).sum())
    try:
        tir = float(np.real([r for r in np.roots(f[::-1]) if abs(np.imag(r)) < 1e-9 and np.real(r) > 0][0]) ** -1 - 1)
    except IndexError:
        tir = np.nan
    ben = np.array([0, 0] + [beneficio] * (sup['anios'] - 1))
    cos = np.array([sup['inversion_inicial'], sup['costo_anual_operacion']] +
                   [costo_rev + sup['costo_anual_operacion']] * (sup['anios'] - 1))
    acum = np.cumsum(f)
    if neto > 0 and acum[-1] > 0:
        i = int(np.argmax(acum > 0))                       # primer año con flujo acumulado positivo
        meses = (i - 1) * 12 + (-acum[i - 1] / f[i]) * 12  # interpolación dentro de ese año
    else:
        meses = np.nan
    return {'beneficio_anual_mm': beneficio / 1e6, 'costo_revision_y_falsas_alarmas_mm': costo_rev / 1e6,
            'costo_operacion_mm': sup['costo_anual_operacion'] / 1e6,
            'flujo_neto_anual_mm': neto / 1e6, 'VPN_mm': vpn / 1e6, 'TIR_%': tir * 100 if tir == tir else np.nan,
            'relacion_BC': float((ben * d).sum() / (cos * d).sum()),
            'ROI_5_anios_%': (f.sum()) / (sup['inversion_inicial']) * 100,
            'recuperacion_meses': meses}


base_fin = flujo(SUP)
sens = []
for adop in [0.25, 0.50, 0.75, 1.00]:
    for miti in [0.10, 0.20, 0.30]:
        s2 = dict(SUP, adopcion=adop, fraccion_mitigable=miti)
        sens.append({'adopcion_%': adop * 100, 'fraccion_mitigable_%': miti * 100, **flujo(s2)})
sens = pd.DataFrame(sens).round(1)
otros = []
for nombre, cambio in [('PDI 30 %', {'pdi': 0.30}), ('PDI 60 %', {'pdi': 0.60}),
                       ('Participación 6 %', {'participacion_banco': 0.06}), ('Participación 20 %', {'participacion_banco': 0.20}),
                       ('Costo operación +50 %', {'costo_anual_operacion': 225_000_000}),
                       ('Inversión +50 %', {'inversion_inicial': 570_000_000})]:
    otros.append({'escenario': nombre, **flujo(dict(SUP, **cambio))})
otros.append({'escenario': 'Incluye 2020 (caso atípico)', **flujo(SUP, deuda_inc_con2020)})
otros.append({'escenario': 'Con la logística (alternativa)', **flujo(SUP, deuda_inc_log)})
# Adopción mínima con la que el VPN deja de ser negativo (punto de equilibrio)
equilibrio = next((a for a in np.arange(0.01, 1.001, 0.01) if flujo(dict(SUP, adopcion=a))['VPN_mm'] > 0), np.nan)
otros = pd.DataFrame([{'escenario': 'Base', **base_fin}] + otros).round(1)
print(f'Adopción de equilibrio (VPN = 0): {equilibrio * 100:.0f} %')
guardar_tabla(anual.round(3), 'a06_deuda_en_riesgo_por_anio')
guardar_tabla(sens, 'a07_sensibilidad_adopcion')
guardar_tabla(otros, 'a08_escenarios_financieros')
guardar_tabla(pd.DataFrame([SUP]).T.rename(columns={0: 'valor'}), 'a09_supuestos_financieros', index=True)
print(anual.round(3).to_string(index=False)); print(otros.to_string(index=False)); print(sens.to_string(index=False))

fig, ax = plt.subplots(figsize=(6.4, 3.4))
for miti, c in [(0.10, '#a5a5a5'), (0.20, '#1f4e79'), (0.30, '#5b9bd5')]:
    d = sens[sens['fraccion_mitigable_%'] == miti * 100]
    ax.plot(d['adopcion_%'], d['VPN_mm'] / 1000, marker='o', color=c, label=f'Pérdida mitigable {miti * 100:.0f} %')
ax.axhline(0, color='k', lw=0.8); ax.set_xlabel('Adopción: alertas sobre las que el comité actúa (%)')
ax.set_ylabel('VPN a 5 años (miles de millones)'); ax.set_title('Sensibilidad del VPN a la adopción')
ax.legend(fontsize=7, frameon=False)
guardar_fig('a04_sensibilidad_vpn')

# Resumen para el documento
lg_c = comp.set_index('modelo')
print(f"""
RESUMEN
Panel: {len(p):,} empresa-año | {p.nit_i.nunique():,} empresas | {p.y.sum()} eventos
Sin fuga: AUC {lg_c.loc['Logística (propuesto)', 'AUC']:.3f} [{ic_auc[0]:.3f}-{ic_auc[1]:.3f}] | captura {lg_c.loc['Logística (propuesto)', 'captura_10%'] * 100:.1f} % [{ic_cap[0] * 100:.1f}-{ic_cap[1] * 100:.1f}]
Con fuga (Guía 4): AUC {lg_c.loc['Logística con fuga (Guía 4)', 'AUC']:.3f} | captura {lg_c.loc['Logística con fuga (Guía 4)', 'captura_10%'] * 100:.1f} %
Deuda incremental frente a la regla (cadena, 2021-2024): árboles {deuda_inc / 1e12:.3f} y logística {deuda_inc_log / 1e12:.3f} billones al año | alertas por año: {alertas:.0f}
Diferencia máxima de AUC entre con y sin fuga: {(res[res.modelo == 'Logística (propuesto)'].set_index('anio_prueba')['AUC'] - res[res.modelo == 'Logística con fuga (Guía 4)'].set_index('anio_prueba')['AUC']).abs().max():.4f}
""")
