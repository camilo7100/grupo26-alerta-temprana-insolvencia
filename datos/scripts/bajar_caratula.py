"""Descarga de la carátula NIIF de Supersociedades (6hqw-m3dm): CIIU, ciudad, departamento, estado y fecha de constitución
de todas las sociedades y años. Uso: python -I scripts/bajar_caratula.py   (desde la carpeta datos/)"""
import requests, pandas as pd, time, sys
BASE='https://www.datos.gov.co/resource/6hqw-m3dm.json'
# conceptos utiles de la caratula (por prefijo para evitar problemas de acentos)
wh=("(concepto like 'Clasificaci%CIIU%' or concepto like 'Ciudad de la direcci%del domicilio' or concepto like 'Departamento de la direcci%del domicilio'"
    " or concepto = 'NIT' or concepto = 'Estado actual' or concepto like 'Fecha de constituci%' or concepto like 'Raz%social de la sociedad' or concepto = 'Tipo societario')")
rows=[];off=0
while True:
    r=requests.get(BASE,params={'$where':wh,'$select':'nit,fecha_corte,concepto,valor','$limit':50000,'$offset':off,'$order':':id'},timeout=180)
    r.raise_for_status(); j=r.json()
    if not j: break
    rows+=j; off+=len(j); print(off,flush=True)
    if len(j)<50000: break
pd.DataFrame(rows).to_parquet('crudos/supersociedades_caratula_conceptos_clave.parquet')
print('listo',len(rows))
