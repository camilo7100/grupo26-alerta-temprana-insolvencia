"""Descarga TODOS los cortes publicados de la base de insolvencia de Supersociedades.

La base solo trae los procesos vigentes en cada fecha; unir todos los cortes recupera los procesos que ya terminaron
(sesgo de supervivencia). Los enlaces se leen de la página de informes, así que el script toma también los cortes nuevos.
Desde Google Colab el sitio bloquea la descarga: correrlo en un computador personal y subir la carpeta a Drive.
Usa curl (en Windows valida el certificado del sitio con el almacén del sistema; la librería requests no reconoce
su cadena de certificados). Nunca se desactiva la verificación.

Uso (desde datos/): python -I scripts/descargar_cortes_insolvencia.py .
Deja los archivos en crudos/bases_insolvencia/ con su nombre original; salta los que ya existen.
"""
import html, os, re, subprocess, sys, urllib.parse

PAGINA = 'https://www.supersociedades.gov.co/es/web/procedimientos-de-insolvencia/informes'
AGENTE = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'

def curl(url, salida=None):
    args = ['curl', '-sSL', '--fail', '--retry', '3', '--compressed', '-A', AGENTE, url]
    if salida:
        args[1:1] = ['-o', salida]
    r = subprocess.run(args, capture_output=True, check=True)
    return r.stdout.decode('utf-8', 'ignore')

def main(base):
    destino = os.path.join(base, 'crudos', 'bases_insolvencia')
    os.makedirs(destino, exist_ok=True)
    pagina = curl(PAGINA)
    # Enlaces a los Excel de la base de insolvencia (cambian de nombre entre años: Base-Soporte, BASE_SOPORTE, Base-datos)
    enlaces = sorted({html.unescape(u) for u in re.findall(r'href="([^"]*nsolvencia[^"]*\.xlsx[^"]*)"', pagina, re.I)})
    print(f'{len(enlaces)} cortes publicados')
    for url in enlaces:
        nombre = urllib.parse.unquote(url.split('?')[0].split('/')[-2])
        archivo = os.path.join(destino, nombre)
        if os.path.exists(archivo) and os.path.getsize(archivo) > 0:
            continue
        try:
            curl(url, archivo + '.part')
            os.replace(archivo + '.part', archivo)
            print('ok', nombre, f'{os.path.getsize(archivo) / 1e3:.0f} KB')
        except subprocess.CalledProcessError as e:
            print('falló', nombre, e.stderr.decode('utf-8', 'ignore')[:80])
    print('archivos en la carpeta:', len([f for f in os.listdir(destino) if f.endswith('.xlsx')]))

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '.')
