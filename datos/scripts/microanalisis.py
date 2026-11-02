"""Microanálisis de las fuentes descargadas y prueba de viabilidad con todas las industrias.

Uso: python -I scripts/microanalisis.py   (desde la carpeta datos/)
Escribe procesados/panel_todas_industrias.parquet (no se sube al repositorio: se regenera con este script)
y procesados/microanalisis_resultados.txt
"""
import sys, glob, os, io
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score, average_precision_score

buf = io.StringIO()
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); buf.write(s + '\n')

# --- 1. Inventario de los CSV completos
out('== Inventario de fuentes CSV')
for f in sorted(glob.glob('crudos/*.csv')):
    try:
        d = pd.read_csv(f, low_memory=False, nrows=None)
    except Exception as e:
        out(os.path.basename(f), 'error', e); continue
    fechas = [c for c in d.columns if any(k in c.lower() for k in ('fecha', 'año', 'ano', 'a_o', 'year'))]
    rango = ''
    if fechas:
        v = d[fechas[0]].astype(str)
        rango = f'{fechas[0]}: {v.min()[:10]} a {v.max()[:10]}'
    out(f'{os.path.basename(f)} | {len(d):,} filas x {d.shape[1]} columnas | {rango}')

# --- 2. Panel de todas las industrias
def leer(prefijo):
    fr = [pd.read_parquet(f) for f in sorted(glob.glob(f'crudos/{prefijo}_*.parquet'))]
    d = pd.concat([x for x in fr if len(x)], ignore_index=True)
    d['anio'] = pd.to_datetime(d['fecha_corte']).dt.year
    d['valor'] = pd.to_numeric(d['valor'], errors='coerce')
    # El portal guarda las tildes como un carácter de reemplazo; se restituyen para nombrar las columnas
    d['concepto'] = (d['concepto'].str.replace('p�rdida', 'pérdida', regex=False)
                     .str.replace('operaci�n', 'operación', regex=False).str.replace('administraci�n', 'administración', regex=False))
    d['nit_i'] = pd.to_numeric(d['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
    d = d.sort_values('numero_radicado').drop_duplicates(['nit_i', 'anio', 'concepto'], keep='last')
    return d.pivot_table(index=['nit_i', 'anio'], columns='concepto', values='valor', aggfunc='first')

b = leer('supersociedades_niif_balance'); r = leer('supersociedades_niif_resultados')
p = b.join(r, how='left').reset_index()
g = lambda c: p[c] if c in p else np.nan
A = g('Total de activos')
p = p[A > 0].copy(); A = p['Total de activos']
p['lev'] = g('Total pasivos') / A
p['liq'] = g('Activos corrientes totales') / g('Pasivos corrientes totales').where(g('Pasivos corrientes totales') > 0)
p['efect'] = g('Efectivo y equivalentes al efectivo') / A
p['ga'] = g('Ganancias acumuladas') / A
p['df'] = (g('Otros pasivos financieros corrientes').fillna(0) + g('Otros pasivos financieros no corrientes').fillna(0)) / A
p['lA'] = np.log(A)
p['roa'] = g('Ganancia (pérdida)') / A
p['margen_op'] = g('Ganancia (pérdida) por actividades de operación') / g('Ingresos de actividades ordinarias').where(g('Ingresos de actividades ordinarias') > 0)
p['cob_int'] = g('Ganancia (pérdida) por actividades de operación') / g('Costos financieros').where(g('Costos financieros') > 0)
p['deuda_fin'] = (g('Otros pasivos financieros corrientes').fillna(0) + g('Otros pasivos financieros no corrientes').fillna(0)).clip(lower=0)

car = pd.read_parquet('crudos/supersociedades_caratula_conceptos_clave.parquet')
car['anio'] = pd.to_datetime(car['fecha_corte']).dt.year
car['nit_i'] = pd.to_numeric(car['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
ciiu = car[car['concepto'].str.contains('CIIU', na=False)].sort_values('anio').groupby('nit_i')['valor'].last().astype(str).str.extract(r'(\d{4})')[0]
p['ciiu2'] = p['nit_i'].map(ciiu).str[:2]

ins = pd.read_excel('crudos/supersociedades_insolvencia_corte_2026-07.xlsx')
ins.columns = [c.replace('�', '').strip() for c in ins.columns]
ycol = [c for c in ins.columns if 'APERTURA' in c][0]
ins['nit_i'] = pd.to_numeric(ins['NIT'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
ins['anio_ap'] = pd.to_numeric(ins[ycol], errors='coerce')
ev = ins.dropna(subset=['nit_i', 'anio_ap']).sort_values('anio_ap').drop_duplicates('nit_i')[['nit_i', 'anio_ap', 'MACROSECTOR']]
p = p.merge(ev, on='nit_i', how='left')
p['y'] = (p['anio_ap'] == p['anio'] + 1).astype(int)
p = p[p['anio_ap'].isna() | (p['anio'] < p['anio_ap'])]
F = ['lev', 'liq', 'efect', 'ga', 'df', 'lA', 'roa', 'margen_op', 'cob_int']
for c in F:
    p[c] = p[c].replace([np.inf, -np.inf], np.nan)
    lo, hi = p[c].quantile([.01, .99]); p[c] = p[c].clip(lo, hi)
for c in ['margen_op', 'cob_int']:
    p[c + '_falta'] = p[c].isna().astype(int); p[c] = p[c].fillna(p[c].median())
F += ['margen_op_falta', 'cob_int_falta']
p = p.dropna(subset=['lev', 'liq', 'efect', 'ga', 'df', 'lA', 'roa'])
p = p[p['anio'].between(2018, 2024)]
p.to_parquet('procesados/panel_todas_industrias.parquet')
out('\n== Panel todas las industrias (estados del año t, evento = apertura en t+1)')
out(p.groupby('anio').agg(empresas=('nit_i', 'nunique'), eventos=('y', 'sum')).assign(tasa=lambda d: (d['eventos'] / d['empresas']).round(4)).to_string())
out('Total empresa-año:', len(p), '| empresas:', p['nit_i'].nunique(), '| eventos:', int(p['y'].sum()))

# --- 3. Validación de origen móvil: entrenar hasta t-1, probar en t
out('\n== Validación de origen móvil (logística con 11 variables; revisión del 10 %)')
mk = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=1000, class_weight='balanced'))
filas = []
for t in range(2020, 2025):
    tr, te = p[p['anio'] < t], p[p['anio'] == t]
    if te['y'].sum() == 0: continue
    m = mk().fit(tr[F], tr['y']); s = m.predict_proba(te[F])[:, 1]
    lev = te['lev'].values
    k = int(0.1 * len(te)); o = np.argsort(-s); ol = np.argsort(-lev)
    y = te['y'].values; D = te['deuda_fin'].values
    tot = (D * y).sum()
    filas.append(dict(anio=t, eventos=int(y.sum()), auc=roc_auc_score(y, s), auc_pr=average_precision_score(y, s), prev=y.mean(),
                      eventos_10=y[o[:k]].sum() / y.sum(), deuda_10=(D[o[:k]] * y[o[:k]]).sum() / tot if tot > 0 else np.nan,
                      deuda_10_apalancamiento=(D[ol[:k]] * y[ol[:k]]).sum() / tot if tot > 0 else np.nan,
                      auc_apalancamiento=roc_auc_score(y, lev)))
res = pd.DataFrame(filas)
out(res.round(3).to_string(index=False))
out('Promedio ponderado por eventos: AUC %.3f | eventos en el 10 %% %.3f | deuda en riesgo en el 10 %% %.3f (regla de apalancamiento %.3f)' % (
    np.average(res['auc'], weights=res['eventos']), np.average(res['eventos_10'], weights=res['eventos']),
    np.nanmean(res['deuda_10']), np.nanmean(res['deuda_10_apalancamiento'])))

# --- 4. Eventos por macrosector en el panel
out('\n== Eventos en el panel por macrosector')
out(p[p['y'] == 1]['MACROSECTOR'].value_counts().to_string())
open('procesados/microanalisis_resultados.txt', 'w', encoding='utf-8').write(buf.getvalue())
