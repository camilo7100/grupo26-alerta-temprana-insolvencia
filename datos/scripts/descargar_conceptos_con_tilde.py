"""Completa los conceptos de resultados cuyo nombre trae tildes (en el portal aparecen con un carácter de reemplazo).
Se consultan con LIKE y '_' como comodín de un carácter; se guardan aparte por año."""
import sys, os, time, requests, pandas as pd
BASE = sys.argv[1]
where_c = ("(concepto like 'Ganancia (p_rdida)' or concepto like 'Ganancia (p_rdida) por actividades de operaci_n' "
           "or concepto like 'Gastos de administraci_n')")
for anio in range(2017, 2026):
    destino = os.path.join(BASE, 'crudos', f'supersociedades_niif_resultados_tildes_{anio}.parquet')
    if os.path.exists(destino):
        continue
    filas, off = [], 0
    while True:
        for i in range(5):
            try:
                r = requests.get('https://www.datos.gov.co/resource/prwj-nzxa.json', timeout=300, params={
                    '$select': 'nit,fecha_corte,punto_entrada,numero_radicado,concepto,valor',
                    '$where': f"periodo='Periodo Actual' and {where_c} and fecha_corte between '{anio}-01-01T00:00:00' and '{anio}-12-31T23:59:59'",
                    '$limit': 50000, '$offset': off, '$order': ':id'}); r.raise_for_status(); break
            except Exception as e:
                time.sleep(10 * (i + 1))
        j = r.json(); filas += j; off += len(j)
        if len(j) < 50000: break
    pd.DataFrame(filas).to_parquet(destino)
    print(anio, len(filas), flush=True)
