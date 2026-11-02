"""Calidad de la variable objetivo con los cortes de la base de insolvencia:
1) sesgo de supervivencia: cuántos procesos del corte de julio de 2024 ya no están en el de julio de 2026;
2) año de apertura de la base (en reorganizaciones en ejecución es el año del acuerdo) frente al año de la fecha de
   auto de admisión, que el corte de octubre de 2026 publica por primera vez, y su efecto en el modelo.
Uso: python -I scripts/micro_etiqueta_fecha_admision.py   (desde datos/, después de microanalisis.py)
Escribe procesados/micro_etiqueta_resultados.txt"""
import sys, io, numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
sys.stdout.reconfigure(encoding='utf-8')

buf = io.StringIO()
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); buf.write(s + '\n')

def corte(nombre):
    # Lee un corte de la base de insolvencia y normaliza encabezados (traen un carácter dañado), NIT y año de apertura
    d = pd.read_excel(f'crudos/supersociedades_insolvencia_{nombre}.xlsx')
    d.columns = [str(x).replace('�', '').strip() for x in d.columns]
    d['nit_i'] = pd.to_numeric(d['NIT'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
    d['anio_ap'] = pd.to_numeric(d['AÑO_DE_APERTURA_CELEBRACION'], errors='coerce')
    return d

# --- 1. Sesgo de supervivencia entre cortes: los procesos terminados salen de la base
a, b = corte('2024-CORTE-JULIO'), corte('corte_2026-07')
salen = set(a['nit_i'].dropna()) - set(b['nit_i'].dropna())
out(f'Procesos en el corte de jul-2024: {a["nit_i"].nunique()} | ya no están en jul-2026: {len(salen)} '
    f'({len(salen) / a["nit_i"].nunique():.1%})')
out('Procesos por año de apertura (jul-2024 / jul-2026):',
    {y: (int((a['anio_ap'] == y).sum()), int((b['anio_ap'] == y).sum())) for y in range(2019, 2025)})

# --- 2. Año de apertura de la base frente a la fecha de auto de admisión (corte de oct-2026)
c = corte('2026-CORTE-OCTUBRE')
c['anio_adm'] = pd.to_datetime(c['FECHA AUTO ADMISION'], errors='coerce').dt.year
out('Diferencia media (años) entre el año de la base y el de admisión, por proceso:',
    (c['anio_ap'] - c['anio_adm']).groupby(c['PROCESO']).mean().round(2).to_dict())
adm = c.dropna(subset=['nit_i', 'anio_adm']).sort_values('anio_adm').drop_duplicates('nit_i').set_index('nit_i')

p = pd.read_parquet('procesados/panel_todas_industrias.parquet')
ev = p[p['y'] == 1]
m = ev['nit_i'].map(adm['anio_adm'])
out('Eventos del panel:', len(ev), '| con fecha de admisión en el corte de oct-2026:', int(m.notna().sum()))
out('Año de la base menos año de admisión:', (ev['anio_ap'] - m).dropna().astype(int).value_counts().sort_index().to_dict())
out('Eventos cuya admisión ocurrió en el año de los estados o antes (estados posiblemente posteriores al evento):',
    int((m <= ev['anio']).sum()))

# Etiqueta corregida: evento = admisión en t+1; se excluyen los años iguales o posteriores a la admisión
q = p.copy()
q['anio_ev'] = q['nit_i'].map(adm['anio_adm']).fillna(q['anio_ap'])
q['y2'] = (q['anio_ev'] == q['anio'] + 1).astype(int)
q = q[q['anio_ev'].isna() | (q['anio'] < q['anio_ev'])]

# Misma validación de origen móvil que microanalisis.py, con ambas etiquetas
F = ['lev', 'liq', 'efect', 'ga', 'df', 'lA', 'roa', 'margen_op', 'cob_int', 'margen_op_falta', 'cob_int_falta']
mk = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=1000, class_weight='balanced'))
for nombre, dd, yy in (('Etiqueta original', p, 'y'), ('Etiqueta con fecha de admisión', q, 'y2')):
    aucs, ev10, n = [], [], []
    for t in range(2020, 2025):
        tr, te = dd[dd['anio'] < t], dd[dd['anio'] == t]
        s = mk().fit(tr[F], tr[yy]).predict_proba(te[F])[:, 1]
        y = te[yy].values; k = int(0.1 * len(te)); o = np.argsort(-s)
        aucs.append(roc_auc_score(y, s)); ev10.append(y[o[:k]].sum() / y.sum()); n.append(int(y.sum()))
    out(f'{nombre}: eventos {int(dd[yy].sum())} | eventos por año {n} | AUC por año {np.round(aucs, 3).tolist()} | '
        f'AUC promedio ponderado {np.average(aucs, weights=n):.3f} | eventos en el 10 % {np.average(ev10, weights=n):.3f}')

open('procesados/micro_etiqueta_resultados.txt', 'w', encoding='utf-8').write(buf.getvalue())
