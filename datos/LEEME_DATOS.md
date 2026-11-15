# Datos del proyecto: instructivo de descarga, inventario y microanálisis

Actualizado el 1 de noviembre de 2026. **El repositorio no guarda archivos de datos** (GitHub no es para eso). Aquí está
todo lo necesario para bajarlos de las fuentes oficiales, entender qué trae cada uno, qué fallas tiene y qué resultados
dio. Si una fuente cambia, este documento y `CAMBIOS.md` dicen qué se esperaba, así que la diferencia es evidente.

## 1. Reconstruir todo en 4 comandos (unos 17 minutos y 200 MB; verificado desde cero el 1 de noviembre de 2026 con resultados idénticos)
Requisitos: Python 3.10 o superior con `pandas pyarrow scikit-learn requests openpyxl`
(`pip install pandas pyarrow scikit-learn requests openpyxl`) e internet. No hace falta cuenta ni clave: todas las
fuentes son abiertas.

Desde la carpeta `datos/` del repositorio:
```bash
python -I scripts/descargar_fuentes.py .
```
```bash
python -I scripts/descargar_conceptos_con_tilde.py .
```
```bash
python -I scripts/bajar_caratula.py
```
```bash
python -I scripts/microanalisis.py
```
- **Qué produce cada comando:**
  1. Supersociedades, Superfinanciera, FNG, estados financieros NIIF 2017-2025 y la base de insolvencia.
  2. Los tres conceptos de resultados cuyo nombre lleva tilde.
  3. La carátula (CIIU, ciudad, estado).
  4. El panel `procesados/panel_todas_industrias.parquet` y `procesados/microanalisis_resultados.txt`.
- **Calidad de la etiqueta (recomendado):** `python -I scripts/micro_etiqueta_fecha_admision.py` mide el sesgo de
  supervivencia entre cortes y reestima el modelo con la fecha exacta de admisión (sección 4).
- **Opcional:** `python -I scripts/micro_eventos_todas_industrias.py` (conteos de eventos por año y macrosector) y
  `python -I scripts/micro_secop_cobertura.py` (consulta SECOP II; tarda unos 5 minutos).
- **Qué se debe obtener:** los números de la sección 4. Si no coinciden, la fuente cambió (ver sección 3).
- **Descargas que se cortan:** los scripts saltan lo que ya existe, así que basta con volver a correrlos. Para refrescar
  un archivo, se borra y se corre otra vez.
- `crudos/registro_descargas.log` guarda la fecha, el tamaño y las filas de cada descarga.

## 2. Fuentes: enlace, contenido y resumen
Todas las de datos.gov.co se consultan con la API Socrata: `https://www.datos.gov.co/resource/<id>.json`. La ficha de
cada una está en `https://www.datos.gov.co/d/<id>`.

| Archivo en `crudos/` | Fuente y enlace | Cómo se baja | Resultado de la descarga (1 nov 2026) | Para qué sirve |
|---|---|---|---|---|
| `supersociedades_niif_balance_AAAA.parquet` (2017-2025) | Supersociedades, estado de situación financiera NIIF, [`pfdp-zks5`](https://www.datos.gov.co/d/pfdp-zks5) | API filtrada: `periodo='Periodo Actual'`, 15 conceptos, por año de `fecha_corte` | 2018-2025: 258.000 a 849.000 filas y 19.414 a 31.396 empresas por año (2017: 203 empresas); 50 MB en total | Activos, pasivos, liquidez, efectivo, deuda financiera, ganancias acumuladas |
| `supersociedades_niif_resultados_AAAA.parquet` y `..._tildes_AAAA.parquet` | Supersociedades, estado de resultados NIIF, [`prwj-nzxa`](https://www.datos.gov.co/d/prwj-nzxa) | Igual; los conceptos con tilde se piden con `LIKE` | 2018-2025: 105.000 a 311.000 filas y unas 29.000 empresas por año; 33 MB | Ingresos, utilidad operativa, costos financieros, utilidad neta |
| `supersociedades_caratula_conceptos_clave.parquet` | Supersociedades, carátula NIIF, [`6hqw-m3dm`](https://www.datos.gov.co/d/6hqw-m3dm) | API: CIIU, ciudad, departamento, NIT, estado, fecha de constitución, razón social, tipo societario | 2.658.667 filas, 44.501 empresas; 26 MB | Sector (CIIU), ubicación y estado |
| `supersociedades_insolvencia_corte_2026-07.xlsx` | Supersociedades, base de procesos de insolvencia, [página de informes](https://www.supersociedades.gov.co/es/web/procedimientos-de-insolvencia/informes) (cortes mensuales desde julio de 2024); [archivo del corte de julio de 2026](https://www.supersociedades.gov.co/documents/58444/9506465/Base-Soporte-Insolvencia-2026-CORTE-JULIO.xlsx/9ee80a0e-b541-9ad4-8ef2-0630089335e3?version=1.0&t=1783363829888) | Descarga directa del Excel (578.537 bytes) | 5.603 procesos vigentes, 15 columnas (NIT, CIIU, macrosector, ciudad, proceso, año de apertura, activo, pasivo, empleos) | **Variable objetivo** |
| `supersociedades_insolvencia_2026-CORTE-OCTUBRE.xlsx` | Mismo origen, corte de octubre de 2026 | Descarga directa (784.022 bytes) | 5.699 procesos, **19 columnas**: agrega la fecha del auto de admisión, la fecha de la reorganización en ejecución y el número del auto | **Fecha exacta del evento** |
| `supersociedades_insolvencia_2024-CORTE-JULIO.xlsx` | Mismo origen, corte de julio de 2024 | Descarga directa | 4.690 procesos, 15 columnas | Medir el sesgo de supervivencia |
| `supersociedades_10000_empresas_mas_grandes.csv` | [`6cat-2gcs`](https://www.datos.gov.co/d/6cat-2gcs) | CSV completo | 50.000 filas (10.000 por año, 2021-2025), 14 columnas; 7 MB | Validación cruzada de cifras y macrosector |
| `supersociedades_sujetos_obligados.csv` | [`dd55-74ss`](https://www.datos.gov.co/d/dd55-74ss) | CSV completo | 161.771 filas, 2021-2025, 9 columnas; 26 MB | Universo vigilado y tipo de supervisión |
| `superfinanciera_cartera_comercial_municipio.parquet` | Superfinanciera, captaciones y colocaciones por municipio, [`u2wk-tfe3`](https://www.datos.gov.co/d/u2wk-tfe3) | CSV completo (125 MB, 80 columnas), del que se guardan 20 columnas: identificación, cartera total, cartera comercial A-E y provisiones | 323.467 filas, trimestral de junio de 2006 a diciembre de 2025 (el portal llega a junio de 2026 por API); 17 MB | **Tamaño del problema** (cartera comercial y calidad) |
| `fng_siniestros_por_ciiu.csv`, `_por_municipio.csv`, `_por_departamento.csv` | Fondo Nacional de Garantías, [`t3ws-gv3u`](https://www.datos.gov.co/d/t3ws-gv3u), [`uyn8-gj6s`](https://www.datos.gov.co/d/uyn8-gj6s), [`gpdi-fk5g`](https://www.datos.gov.co/d/gpdi-fk5g) | CSV completo | 5.888, 10.368 y 515 filas; 2010-2025 | Siniestralidad por sector y región (extensión sectorial) |
| `fng_movilizacion_mensual_intermediario.csv` | FNG, [`xbk8-edux`](https://www.datos.gov.co/d/xbk8-edux) | CSV completo | 12.350 filas, mensual 2009-2026 | Crédito garantizado por banco |
| `procesados/secop_contratos_muestra_panel.parquet` | SECOP II contratos, [`jbjy-vk9h`](https://www.datos.gov.co/d/jbjy-vk9h) (también suspensiones [`u99c-7mfm`](https://www.datos.gov.co/d/u99c-7mfm) y multas SECOP I [`4n4q-k399`](https://www.datos.gov.co/d/4n4q-k399)) | API por NIT de proveedor (`micro_secop_cobertura.py`) | 2.802 filas NIT-año (1.531 empresas con evento y 3.000 sin evento) | Señal más frecuente que la anual |

**Licencia:** los conjuntos de datos.gov.co se publican como datos abiertos; citar la entidad y el id. Los sujetos
obligados traen correos y direcciones de notificación de empresas: no se usan en el modelo ni se publican.

**Fuentes evaluadas que no se bajan:**
- **RUES** (`c82u-588k`): solo trae la foto actual de la matrícula, sin historia, así que no permite retroprueba.
- **Tasas activas de la Superfinanciera** (`w9zh-vetq`): consulta muy pesada; no es necesaria para la opción A.
- **Datos de vivienda de la Guía 2** (IGAC, SNR, Minvivienda, UNGRD): fuera del alcance de la opción A.

## 3. Deficiencias conocidas de cada fuente y cómo se tratan
| Fuente | Deficiencia | Tratamiento |
|---|---|---|
| NIIF (balance y resultados) | Las tildes llegan como un carácter dañado (U+FFFD) en los nombres de concepto; una consulta exacta con tilde devuelve 0 filas | `LIKE` con `_` como comodín (`descargar_conceptos_con_tilde.py`) y normalización al leer (`microanalisis.py`) |
| NIIF | 2015 y 2016 usan otros nombres de concepto (0 filas); 2017 solo trae 203 empresas | El panel empieza en 2018 |
| NIIF | Una empresa puede tener varios radicados por año (reenvíos); 2022 trae el doble de filas | Se conserva el último radicado por NIT, año y concepto |
| NIIF | `fecha_corte` es el cierre contable (31 dic); los estados se radican en el año siguiente | La alerta se fecha con la radicación (prefijo del radicado t+1) para evitar fuga de información |
| NIIF | NIT con formatos distintos (puntos, guiones, dígito de verificación) | Se dejan solo los dígitos (`nit_i`) |
| NIIF | Valores extremos y divisiones por cero en las razones | Recorte en los percentiles 1 y 99; indicador de faltante para margen y cobertura |
| Carátula | CIIU y ciudad solo desde 2020 | Se usa el último CIIU conocido de cada empresa |
| Insolvencia | Solo procesos **vigentes**: el 14,5 % de los procesos del corte de julio de 2024 ya no está en el de julio de 2026, y las aperturas de 2023 pasan de 1.036 a 637 (−39 %) | Unir los cortes mensuales publicados desde julio de 2024 y archivar cada corte nuevo; declarar el sesgo anterior a 2024 |
| Insolvencia | El campo `AÑO_DE_APERTURA_CELEBRACION` es el año de admisión en los trámites, pero en las **reorganizaciones en ejecución** (56 % de la base) es el año en que se celebró el acuerdo, en promedio 1,3 años después de la admisión. El 62 % de los eventos del panel (949 de 1.531) ya estaba admitido en el año de sus estados o antes | Usar la **fecha del auto de admisión** (desde el corte de octubre de 2026) y excluir los estados del año de admisión en adelante (`micro_etiqueta_fecha_admision.py`) |
| Insolvencia | Hasta septiembre de 2026 los cortes solo traían el año; desde octubre de 2026 el Excel pasó de 15 a 19 columnas | Leer las columnas por nombre, no por posición |
| Insolvencia | Solo el 49 % de los procesos cruza por NIT con los NIIF (empresas pequeñas que no reportan) | Se reporta la cobertura; el universo del modelo son quienes reportan NIIF |
| Insolvencia | Los encabezados traen el carácter dañado | Se limpian al leer |
| 10.000 más grandes | Montos como texto con `$` y en billones | Solo para validación |
| Sujetos obligados | En 2025 las columnas de dirección y estado vienen intercambiadas | No se usan esas columnas |
| Superfinanciera | Códigos de departamento propios (no DANE); municipio de la oficina, no del deudor; filas de total | Solo se usa el total nacional |
| FNG | 2025 parece incompleto | No se usa 2025 para tendencias |
| SECOP II | Solo cubre a quien contrata con el Estado (19 % de las empresas con evento) | Señal complementaria, no requisito |

## 4. Resultados que se deben reproducir (`procesados/microanalisis_resultados.txt`)
**Panel** (estados del año t; evento = apertura de insolvencia en t+1): 187.622 empresa-año, 37.165 empresas y
**1.531 eventos** (2018-2024).

| Año de los estados | Empresas | Eventos | Tasa |
|---|---|---|---|
| 2018 | 18.988 | 84 | 0,44 % |
| 2019 | 25.000 | 89 | 0,36 % |
| 2020 | 28.350 | 256 | 0,90 % |
| 2021 | 28.107 | 288 | 1,02 % |
| 2022 | 29.760 | 242 | 0,81 % |
| 2023 | 29.781 | 289 | 0,97 % |
| 2024 | 27.636 | 283 | 1,02 % |

**Eventos por macrosector:** servicios 386, comercio 354, manufactura 323, construcción 264, agropecuario 100,
transporte 57 y minería 46.

**Validación de origen móvil** (entrenar con todos los años anteriores y probar en cada año; logística con 11 variables;
revisar el 10 % más riesgoso):

| Año de prueba | Eventos | AUC | AUC del apalancamiento | Eventos en el 10 % | Deuda en riesgo en el 10 % | Ídem, regla de apalancamiento |
|---|---|---|---|---|---|---|
| 2020 | 256 | 0,81 | 0,75 | 46 % | 17 % | 16 % |
| 2021 | 288 | 0,82 | 0,79 | 45 % | 65 % | 52 % |
| 2022 | 242 | 0,81 | 0,76 | 46 % | 50 % | 62 % |
| 2023 | 289 | 0,86 | 0,80 | 55 % | 65 % | 55 % |
| 2024 | 283 | 0,85 | 0,79 | 47 % | 75 % | 68 % |
| **Promedio** | | **0,83** | | **48 %** | **54 %** | **50 %** |

**Lectura:**
- Con todas las industrias el modelo supervisado es viable: más de 1.500 eventos y un AUC estable.
- La ventaja en deuda en riesgo frente a la regla simple es pequeña y cambia según el año (en 2022 gana la regla).
- El aporte consistente está en detectar eventos.

**Viabilidad por año de apertura** (todas las industrias; procesos de la base de insolvencia y cuántos tienen NIIF del
año previo):

| Año de apertura | 2017-2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (a julio) | Total |
|---|---|---|---|---|---|---|---|---|
| Procesos | 633 | 630 | 648 | 637 | 916 | 1.055 | 730 | 5.249 |
| Con NIIF previo | 271 | 259 | 290 | 245 | 291 | 285 | 161 | 1.802 |

**Calidad de la etiqueta** (`procesados/micro_etiqueta_resultados.txt`):
- **Supervivencia:** 679 de 4.690 procesos (14,5 %) salieron de la base entre julio de 2024 y julio de 2026.
- **Fecha de admisión:** con la etiqueta corregida (evento = admisión en t+1, sin estados posteriores a la admisión)
  quedan **1.059 eventos** (109, 113, 166, 202 y 198 en 2020-2024).
  - AUC promedio: **0,852** frente a 0,831 de la etiqueta original.
  - Eventos detectados al revisar el 10 %: **55,8 %** frente a 47,8 %.
  - El modelo sigue siendo viable y la etiqueta corregida es la que debe usarse.

**SECOP II:**
- **Cobertura:** el 19,4 % de las empresas con evento (297) y el 13,7 % de las sin evento firmaron contratos desde 2017.
- **Señal:** entre las contratistas con evento, los contratos pasan de 3,35 (año t-1) a 2,83 (año previo al evento).
  Es una señal débil y descriptiva.

**Tamaño del problema** (Superfinanciera, total nacional, junio de 2026, consultado por API):
- cartera total: 767 billones de pesos;
- cartera comercial: 414 billones;
- cartera comercial en categorías C a E: 21,4 billones (5,2 %).

## 5. Eficiencias aplicadas
- **NIIF:** se bajan solo los 24 conceptos que usan las razones, no el formulario completo. Pesan 83 MB en parquet.
- **Superfinanciera:** se conservan 20 de 80 columnas (de 125 MB a 17 MB, mismas filas).
- **Parquet en vez de CSV:** para todo lo grande (lectura más rápida y archivos más livianos).
- **Descargas incrementales:** reintentos con pausas y salto de lo que ya existe.
- **Panel y resultados:** se regeneran en un comando; nada se edita a mano.

## 6. Scripts (`scripts/`)
| Script | Qué hace |
|---|---|
| `descargar_fuentes.py` | Baja todas las fuentes de la sección 2 salvo los conceptos con tilde, la carátula y SECOP (incluye los tres cortes de insolvencia) |
| `descargar_conceptos_con_tilde.py` | Completa los conceptos de resultados con tilde (`LIKE`) |
| `bajar_caratula.py` | Baja la carátula NIIF |
| `microanalisis.py` | Construye el panel, las razones y la validación de origen móvil |
| `micro_eventos_todas_industrias.py` | Cuenta empresas que reportan y eventos por año y macrosector |
| `micro_secop_cobertura.py` | Mide la cobertura y la señal de SECOP II sobre el panel |
| `micro_etiqueta_fecha_admision.py` | Mide el sesgo de supervivencia entre cortes y compara la etiqueta original con la de fecha de admisión |
| `descargar_cortes_insolvencia.py` | Baja **todos** los cortes publicados de la base de insolvencia (44 al 15 de noviembre de 2026) a `crudos/bases_insolvencia/`, leyendo los enlaces de la página de informes. Usa curl; desde Colab el sitio bloquea la descarga |
| `guia4_calidad_limpieza.ipynb` | Guía 4, Partes I (calidad) y II (limpieza), de Diana |
| `guia4_entendimiento.ipynb` | Guía 4, Parte III (entendimiento) y conclusiones. Reconstruye el panel limpio con los 41 cortes de la Parte II: 60.266 empresa-año, 11.568 empresas y 396 eventos; AUC de 0,83 con origen móvil 2020-2024. Deja tablas y figuras en `docs/guia4/` |
| `micro_cadena_inmobiliaria.py` | Cifras de la cadena de valor inmobiliaria (núcleo CIIU 41-43 y 68 más proveedores de la obra): procesos, cruce con NIIF, supervivencia, etiqueta y origen móvil. Resultados esperados: núcleo 789 procesos 2017-2026, proveedores 328; panel con 458 eventos; AUC 0,80 (etiqueta original) y 0,83 (fecha de admisión) |
