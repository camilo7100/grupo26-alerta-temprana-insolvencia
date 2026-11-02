"""Cobertura de SECOP II (contratos públicos por NIT y fecha) sobre el panel de todas las industrias.
Mide qué fracción de empresas con y sin evento de insolvencia firmó contratos públicos y cómo cambia su contratación antes del evento."""
import sys, time, requests, numpy as np, pandas as pd
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
p = pd.read_parquet('procesados/panel_todas_industrias.parquet')
ev = p[p['y'] == 1][['nit_i', 'anio']].drop_duplicates('nit_i')
rng = np.random.RandomState(0)
no_ev_nits = p[~p['nit_i'].isin(ev['nit_i'])]['nit_i'].drop_duplicates().sample(3000, random_state=0)
nits = list(ev['nit_i'].astype('int64').astype(str)) + list(no_ev_nits.astype('int64').astype(str))
rows = []
for i in range(0, len(nits), 150):
    lote = ','.join(f"'{n}'" for n in nits[i:i + 150])
    for t in range(4):
        try:
            r = requests.get('https://www.datos.gov.co/resource/jbjy-vk9h.json', timeout=180, params={
                '$select': "documento_proveedor, date_extract_y(fecha_de_firma) as anio, count(*) as n, sum(valor_del_contrato) as valor",
                '$where': f"documento_proveedor in ({lote}) and fecha_de_firma >= '2017-01-01T00:00:00'",
                '$group': 'documento_proveedor, anio', '$limit': 50000}); r.raise_for_status(); break
        except Exception as e:
            time.sleep(10 * (t + 1))
    rows += r.json()
s = pd.DataFrame(rows)
s['nit_i'] = pd.to_numeric(s['documento_proveedor'], errors='coerce'); s['anio'] = pd.to_numeric(s['anio']); s['n'] = pd.to_numeric(s['n'])
s.to_parquet('procesados/secop_contratos_muestra_panel.parquet')
con = set(s['nit_i'])
print('Empresas con evento con algún contrato SECOP II desde 2017: %.1f %% (%d de %d)' % (100 * ev['nit_i'].isin(con).mean(), ev['nit_i'].isin(con).sum(), len(ev)))
print('Empresas sin evento (muestra de 3.000) con algún contrato: %.1f %%' % (100 * no_ev_nits.isin(con).mean()))
# contratos en el año de los estados (t) y año previo (t-1) para empresas con evento que contratan
m = ev.merge(s, on='nit_i', how='inner', suffixes=('_ev', ''))
m['rel'] = m['anio'] - m['anio_ev']   # 0 = año de los estados; el evento ocurre en anio_ev+1
print('Contratos promedio por empresa contratista con evento, según año relativo al año de los estados (evento en +1):')
print(m.groupby('rel')['n'].agg(['mean', 'size']).loc[-3:1].round(2).to_string())
