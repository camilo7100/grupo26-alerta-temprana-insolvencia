"""Descarga las fuentes públicas del proyecto (alerta temprana de insolvencia, todas las industrias).

Uso: python -I scripts/descargar_fuentes.py .   (desde la carpeta datos/)
Deja cada fuente en crudos/ y un registro en crudos/registro_descargas.log. Salta lo que ya existe:
para refrescar un archivo, se borra y se vuelve a correr.
Las fuentes pequeñas se bajan completas en CSV; la de la Superfinanciera pesa 125 MB y se guarda solo
con las columnas de cartera comercial en parquet. Los estados financieros NIIF se bajan filtrados a los
conceptos que sirven para razones financieras (todas las empresas, desde 2017: 2015 y 2016 usan otros nombres).
"""
import sys, time, os, requests, pandas as pd

BASE = sys.argv[1]
CRUDOS = os.path.join(BASE, 'crudos')
LOG = os.path.join(CRUDOS, 'registro_descargas.log')


def log(msg):
    linea = time.strftime('%Y-%m-%d %H:%M:%S ') + msg
    print(linea, flush=True)
    with open(LOG, 'a', encoding='utf-8') as f:
        f.write(linea + '\n')


def get(url, **kw):
    # Reintenta con pausas porque el portal corta consultas largas
    for intento in range(5):
        try:
            r = requests.get(url, timeout=300, **kw)
            r.raise_for_status()
            return r
        except Exception as e:
            log(f'reintento {intento + 1} {url[:80]} {str(e)[:80]}')
            time.sleep(10 * (intento + 1))
    raise RuntimeError('falló ' + url)


# 1) Conjuntos pequeños o medianos: CSV completo desde datos.gov.co
COMPLETOS = {
    '6cat-2gcs': 'supersociedades_10000_empresas_mas_grandes',
    'dd55-74ss': 'supersociedades_sujetos_obligados',
    'uyn8-gj6s': 'fng_siniestros_por_municipio',
    't3ws-gv3u': 'fng_siniestros_por_ciiu',
    'gpdi-fk5g': 'fng_siniestros_por_departamento',
    'xbk8-edux': 'fng_movilizacion_mensual_intermediario',
}
for ident, nombre in COMPLETOS.items():
    destino = os.path.join(CRUDOS, f'{nombre}.csv')
    if os.path.exists(destino):
        log(f'ya existe {nombre}')
        continue
    r = get(f'https://www.datos.gov.co/api/views/{ident}/rows.csv?accessType=DOWNLOAD')
    with open(destino, 'wb') as f:
        f.write(r.content)
    log(f'ok {nombre} ({ident}) {len(r.content) / 1e6:.1f} MB')

# Superfinanciera, captaciones y colocaciones por municipio (u2wk-tfe3): el CSV completo supera el límite
# de GitHub, así que se conservan solo las columnas de identificación, cartera total y cartera comercial
destino = os.path.join(CRUDOS, 'superfinanciera_cartera_comercial_municipio.parquet')
if os.path.exists(destino):
    log('ya existe superfinanciera_cartera_comercial_municipio')
else:
    import io
    r = get('https://www.datos.gov.co/api/views/u2wk-tfe3/rows.csv?accessType=DOWNLOAD')
    d = pd.read_csv(io.BytesIO(r.content), low_memory=False)
    cols = list(d.columns[:6]) + ['Cartera de créditos'] + [c for c in d.columns if 'comerciales' in c] + [
        'Provisión general', 'Componente contracíclico provisión individual']
    d[cols].to_parquet(destino, compression='zstd')
    log(f'ok superfinanciera_cartera_comercial_municipio (u2wk-tfe3) {len(d):,} filas, {len(cols)} columnas')

# 2) Estados financieros NIIF de todas las empresas, conceptos clave, periodo actual, por año de corte
CONCEPTOS = {
    'pfdp-zks5': ('supersociedades_niif_balance', [
        'Total de activos', 'Activos corrientes totales', 'Total pasivos', 'Pasivos corrientes totales',
        'Total de pasivos no corrientes', 'Patrimonio total', 'Efectivo y equivalentes al efectivo',
        'Inventarios corrientes', 'Cuentas comerciales por cobrar y otras cuentas por cobrar corrientes',
        'Cuentas por pagar comerciales y otras cuentas por pagar corrientes', 'Otros pasivos financieros corrientes',
        'Otros pasivos financieros no corrientes', 'Ganancias acumuladas', 'Capital emitido',
        'Propiedades, planta y equipo']),
    'prwj-nzxa': ('supersociedades_niif_resultados', [
        'Ingresos de actividades ordinarias', 'Costo de ventas', 'Ganancia bruta',
        'Ganancia (pérdida) por actividades de operación', 'Costos financieros', 'Ganancia (pérdida)',
        'Gastos de administración', 'Gastos de ventas', 'Ingreso (gasto) por impuestos']),
}
q = lambda xs: ','.join("'" + x.replace("'", "''") + "'" for x in xs)
for ident, (nombre, conceptos) in CONCEPTOS.items():
    for anio in range(2017, 2026):
        destino = os.path.join(CRUDOS, f'{nombre}_{anio}.parquet')
        if os.path.exists(destino):
            log(f'ya existe {nombre}_{anio}')
            continue
        filas, off = [], 0
        where = (f"periodo='Periodo Actual' and concepto in ({q(conceptos)}) and "
                 f"fecha_corte between '{anio}-01-01T00:00:00' and '{anio}-12-31T23:59:59'")
        while True:
            r = get(f'https://www.datos.gov.co/resource/{ident}.json', params={
                '$select': 'nit,fecha_corte,punto_entrada,numero_radicado,concepto,valor',
                '$where': where, '$limit': 50000, '$offset': off, '$order': ':id'})
            j = r.json()
            filas += j
            off += len(j)
            if len(j) < 50000:
                break
        pd.DataFrame(filas).to_parquet(destino)
        log(f'ok {nombre}_{anio}: {len(filas)} filas')
# 3) Base de procesos de insolvencia de Supersociedades (Excel, corte mensual; no está en datos.gov.co).
# Los cortes se publican en https://www.supersociedades.gov.co/es/web/procedimientos-de-insolvencia/informes
# (hay cortes mensuales desde julio de 2024). Se fijan tres para reproducir los resultados:
# - julio de 2026: el que usa microanalisis.py;
# - julio de 2024: para medir el sesgo de supervivencia (procesos terminados que salen de la base);
# - octubre de 2026: el primero que trae la fecha exacta del auto de admisión (19 columnas en vez de 15).
DOC = 'https://www.supersociedades.gov.co/documents/58444/'
CORTES = {
    'corte_2026-07': DOC + '9506465/Base-Soporte-Insolvencia-2026-CORTE-JULIO.xlsx/9ee80a0e-b541-9ad4-8ef2-0630089335e3?version=1.0&t=1783363829888',
    '2024-CORTE-JULIO': DOC + '7803983/Base-Soporte-Insolvencia-2024-CORTE-JULIO.xlsx/2927259f-45e3-24ea-9f53-a76e48b3ec26?version=3.0&t=1725573681147',
    '2026-CORTE-OCTUBRE': DOC + '9506465/Base-Soporte-Insolvencia-2026-CORTE-OCTUBRE.xlsx/3505ebea-c49e-c42f-00ea-48b443a1bc39?version=1.0&t=1791380389241',
}
for nombre, url in CORTES.items():
    destino = os.path.join(CRUDOS, f'supersociedades_insolvencia_{nombre}.xlsx')
    if os.path.exists(destino):
        log(f'ya existe supersociedades_insolvencia_{nombre}')
        continue
    r = get(url)
    with open(destino, 'wb') as f:
        f.write(r.content)
    log(f'ok supersociedades_insolvencia_{nombre} {len(r.content) / 1e6:.1f} MB')
log('descarga terminada')
