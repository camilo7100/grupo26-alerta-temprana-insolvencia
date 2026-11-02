"""Cifras de la cadena de valor inmobiliaria (alcance del video de avance y de la Guía 3):
núcleo = constructoras e inmobiliarias (CIIU 41, 42, 43 y 68); proveedores = insumos y servicios de la obra.
1) procesos de insolvencia 2017-2026 por grupo y cuántos tienen estados financieros NIIF del año previo;
2) sesgo de supervivencia en la cadena (procesos del corte de jul-2024 que ya no están en jul-2026);
3) calidad de la etiqueta en la cadena (año de la base frente a la fecha de auto de admisión del corte de oct-2026);
4) validación de origen móvil 2020-2024 en la cadena: modelo entrenado solo con la cadena y modelo entrenado con todas
   las industrias y evaluado en la cadena, con la etiqueta original y con la fecha de admisión.
Uso: python -I scripts/micro_cadena_inmobiliaria.py   (desde datos/, después de microanalisis.py)
Escribe procesados/micro_cadena_resultados.txt"""
import sys, io, glob, numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
sys.stdout.reconfigure(encoding='utf-8')

buf = io.StringIO()
def out(*a):
    s = ' '.join(str(x) for x in a)
    print(s, flush=True); buf.write(s + '\n')

NUCLEO = ('41', '42', '43', '68')
# Proveedores de la obra: canteras, carpintería de obra, minerales no metálicos (cemento, concreto, ladrillo, vidrio
# plano y demás), siderurgia, estructuras metálicas, comercio de materiales y ferretería, arquitectura e ingeniería y
# alquiler de maquinaria
PROVEEDORES = ('0811', '0812', '1630', '2391', '2392', '2393', '2394', '2395', '2396', '2399', '2410', '2511',
               '4663', '4752', '7110', '7730')

def grupo(c4):
    c4 = str(c4)
    if c4[:2] in NUCLEO: return 'Núcleo'
    if c4 in PROVEEDORES: return 'Proveedores'
    return None

def corte(nombre):
    d = pd.read_excel(f'crudos/supersociedades_insolvencia_{nombre}.xlsx')
    d.columns = [str(x).replace('�', '').strip() for x in d.columns]
    d['nit_i'] = pd.to_numeric(d['NIT'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
    d['anio_ap'] = pd.to_numeric(d['AÑO_DE_APERTURA_CELEBRACION'], errors='coerce')
    d['ciiu4'] = d['CIIU'].astype(str).str.extract(r'(\d{3,4})')[0].str.zfill(4)
    d['grupo'] = d['ciiu4'].map(grupo)
    return d

# --- 1. Procesos 2017-2026 y cuántos tienen estados financieros del año previo
ins = corte('corte_2026-07')
niif = pd.concat([pd.read_parquet(f, columns=['nit', 'fecha_corte']) for f in sorted(glob.glob('crudos/supersociedades_niif_balance_*.parquet'))])
niif['nit_i'] = pd.to_numeric(niif['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
niif['anio'] = pd.to_datetime(niif['fecha_corte']).dt.year
tiene = set(zip(niif['nit_i'], niif['anio']))
e = ins[ins['anio_ap'].between(2017, 2026) & ins['grupo'].notna()].sort_values('anio_ap').drop_duplicates('nit_i').copy()
e['con_niif'] = [(n, a - 1) in tiene for n, a in zip(e['nit_i'], e['anio_ap'])]
out('== Procesos de insolvencia 2017-2026 (corte jul-2026)')
out(e.groupby('grupo').agg(procesos=('nit_i', 'size'), con_niif_previo=('con_niif', 'sum')).to_string())
out('Por año (cadena completa):')
out(e.groupby('anio_ap').agg(procesos=('nit_i', 'size'), con_niif_previo=('con_niif', 'sum')).T.to_string())
out('Proveedores por CIIU:', e[e['grupo'] == 'Proveedores']['ciiu4'].value_counts().to_dict())

# --- 2. Sesgo de supervivencia en la cadena
a, b = corte('2024-CORTE-JULIO'), corte('corte_2026-07')
ac = a[a['grupo'].notna()]
salen = set(ac['nit_i'].dropna()) - set(b['nit_i'].dropna())
out(f'\n== Supervivencia: procesos de la cadena en jul-2024: {ac["nit_i"].nunique()} | ya no están en jul-2026: '
    f'{len(salen)} ({len(salen) / ac["nit_i"].nunique():.1%})')

# --- 3. Etiqueta: año de la base frente a la fecha de admisión
c = corte('2026-CORTE-OCTUBRE')
c['anio_adm'] = pd.to_datetime(c['FECHA AUTO ADMISION'], errors='coerce').dt.year
adm = c.dropna(subset=['nit_i', 'anio_adm']).sort_values('anio_adm').drop_duplicates('nit_i').set_index('nit_i')
cc = c[c['grupo'].notna()]
out('\n== Etiqueta en la cadena: diferencia media (años) entre el año de la base y el de admisión, por proceso:',
    (cc['anio_ap'] - cc['anio_adm']).groupby(cc['PROCESO']).mean().round(2).to_dict())
out('Procesos de la cadena por tipo:', cc['PROCESO'].value_counts().to_dict())

# --- 4. Panel de la cadena y validación de origen móvil
car = pd.read_parquet('crudos/supersociedades_caratula_conceptos_clave.parquet')
car['anio'] = pd.to_datetime(car['fecha_corte']).dt.year
car['nit_i'] = pd.to_numeric(car['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
ciiu = car[car['concepto'].str.contains('CIIU', na=False)].sort_values('anio').groupby('nit_i')['valor'].last().astype(str).str.extract(r'(\d{4})')[0]
p = pd.read_parquet('procesados/panel_todas_industrias.parquet')
p['grupo'] = p['nit_i'].map(ciiu).map(lambda x: grupo(x) if isinstance(x, str) else None)
ev = p[(p['y'] == 1) & p['grupo'].notna()]
m = ev['nit_i'].map(adm['anio_adm'])
out(f'\n== Panel 2018-2024: empresa-año de la cadena {int(p["grupo"].notna().sum())} | empresas '
    f'{p.loc[p["grupo"].notna(), "nit_i"].nunique()} | eventos {len(ev)} (núcleo {int((ev["grupo"] == "Núcleo").sum())}, '
    f'proveedores {int((ev["grupo"] == "Proveedores").sum())})')
out(f'Eventos de la cadena ya admitidos en el año de sus estados o antes: {int((m <= ev["anio"]).sum())} de {len(ev)} '
    f'({(m <= ev["anio"]).mean():.1%})')

q = p.copy()
q['anio_ev'] = q['nit_i'].map(adm['anio_adm']).fillna(q['anio_ap'])
q['y2'] = (q['anio_ev'] == q['anio'] + 1).astype(int)
q = q[q['anio_ev'].isna() | (q['anio'] < q['anio_ev'])]

F = ['lev', 'liq', 'efect', 'ga', 'df', 'lA', 'roa', 'margen_op', 'cob_int', 'margen_op_falta', 'cob_int_falta']
mk = lambda: make_pipeline(StandardScaler(), LogisticRegression(C=0.3, max_iter=1000, class_weight='balanced'))
out('\n== Origen móvil 2020-2024 evaluado solo en la cadena (revisión del 10 % de la cadena)')
for etiqueta, dd, yy in (('original', p, 'y'), ('fecha de admisión', q, 'y2')):
    for entreno in ('solo cadena', 'todas las industrias'):
        aucs, ev10, n, alertas = [], [], [], []
        for t in range(2020, 2025):
            base = dd[dd['grupo'].notna()] if entreno == 'solo cadena' else dd
            tr = base[base['anio'] < t]; te = dd[(dd['anio'] == t) & dd['grupo'].notna()]
            if te[yy].sum() == 0: continue
            s = mk().fit(tr[F], tr[yy]).predict_proba(te[F])[:, 1]
            y = te[yy].values; k = int(0.1 * len(te)); o = np.argsort(-s)
            aucs.append(roc_auc_score(y, s)); ev10.append(y[o[:k]].sum() / y.sum()); n.append(int(y.sum()))
            alertas.append(k / max(y[o[:k]].sum(), 1))
        out(f'Etiqueta {etiqueta}, entrenado con {entreno}: eventos por año {n} | AUC por año {np.round(aucs, 3).tolist()} | '
            f'AUC ponderado {np.average(aucs, weights=n):.3f} | eventos en el 10 % {np.average(ev10, weights=n):.3f} | '
            f'alertas por evento {np.average(alertas, weights=n):.1f}')

open('procesados/micro_cadena_resultados.txt', 'w', encoding='utf-8').write(buf.getvalue())
