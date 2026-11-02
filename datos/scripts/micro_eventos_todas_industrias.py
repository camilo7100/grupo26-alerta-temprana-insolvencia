"""Cuenta empresas con estados financieros y eventos de insolvencia por año y macrosector (todas las industrias)."""
import sys, pandas as pd
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
car = pd.read_parquet('crudos/supersociedades_caratula_conceptos_clave.parquet')
car['anio'] = pd.to_datetime(car['fecha_corte']).dt.year
car['nit_i'] = pd.to_numeric(car['nit'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
rep = car.groupby('anio')['nit_i'].nunique()
print('Empresas que reportan NIIF por año (carátula):'); print(rep.to_string())
pares = set(zip(car['nit_i'], car['anio']))
d = pd.read_excel('crudos/supersociedades_insolvencia_corte_2026-07.xlsx')
d.columns = [c.replace('\ufffd', '').strip() for c in d.columns]
ycol = [c for c in d.columns if 'APERTURA' in c][0]
d['anio_ap'] = pd.to_numeric(d[ycol], errors='coerce')
d['nit_i'] = pd.to_numeric(d['NIT'].astype(str).str.replace(r'\D', '', regex=True), errors='coerce')
d = d[d['anio_ap'].between(2017, 2026)]
d['niif_prev'] = [(n, int(a) - 1) in pares for n, a in zip(d['nit_i'], d['anio_ap'])]
t = d.groupby('anio_ap').agg(procesos=('nit_i', 'size'), con_niif_anio_previo=('niif_prev', 'sum'))
print('\nProcesos de insolvencia por año de apertura (todas las industrias):'); print(t.to_string())
m = d.groupby('MACROSECTOR').agg(procesos=('nit_i', 'size'), con_niif_anio_previo=('niif_prev', 'sum')).sort_values('procesos', ascending=False)
print('\nPor macrosector (2017-2026):'); print(m.to_string())
print('\nTOTAL con NIIF previo:', int(d['niif_prev'].sum()), 'de', len(d))
print(d['PROCESO'].value_counts().to_string())
