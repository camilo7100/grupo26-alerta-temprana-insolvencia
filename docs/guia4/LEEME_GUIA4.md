# Guía 4: materia prima para el informe ejecutivo

Estado al 15 de noviembre de 2026. Con lo de esta carpeta y las tablas de Diana ya está **todo el insumo para escribir el informe**
(máximo 10 páginas). Solo falta redactarlo.

## Qué pide la guía y de dónde sale cada parte

| Parte del informe (rúbrica) | Peso | Insumo | Dónde está |
|---|---|---|---|
| 1. Características de calidad: completitud, consistencia, claridad y formato, y concordancia con el problema | 10 % | Indicadores por fuente y dimensión | Tablas de Diana en Drive: `procesados/guia4/tabla_indicadores_calidad.xlsx` y `tabla_resumen_calidad.xlsx`; cuaderno `datos/scripts/guia4_calidad_limpieza.ipynb`, sección 2 |
| 2. Causas y resultados de la limpieza | 45 % | Paso a paso con filas, empresas y eventos, y tratamiento de extremos | Tablas de Diana: `tabla_limpieza_antes_despues.xlsx` y `tabla_extremos.xlsx`; cuaderno de calidad y limpieza, sección 3; reconstrucción en `guia4_entendimiento.ipynb`, sección 1 |
| 3. Resultados del entendimiento y su coherencia con el problema de negocio | 45 % | Estadísticas, segmentación, agrupación, variables importantes, reducción de dimensiones y validación | `datos/scripts/guia4_entendimiento.ipynb` (secciones 2 a 4), tablas `tablas/t01`–`t12` y figuras `figuras/f01`–`f05` |
| 4. Anexos técnicos (obligatorios, no se califican) | — | Los dos cuadernos con sus resultados | `datos/scripts/guia4_calidad_limpieza.ipynb` y `datos/scripts/guia4_entendimiento.ipynb` |

## Cifras clave para redactar

**Datos de partida (Partes I y II, Diana):**
- 41 cortes de insolvencia (diciembre de 2019 a octubre de 2026): 195.303 filas y 8.234 empresas. Recuperan 2.633 empresas
  frente a usar solo el corte de julio de 2026.
- Estados financieros NIIF: 224.598 empresa-año y 39.311 empresas (2017-2025); 15,5 % de las filas son reenvíos.
- Insolvencia: 10 formatos de columnas distintos entre cortes; fecha de admisión solo en los cortes recientes; 23 formatos de fecha.
- Carátula: 95,7 % de las empresas con NIIF tiene CIIU; el CIIU coincide con el de insolvencia en el 85,1 %.

**Limpieza (paso 10 de la tabla de Diana):** panel final de 60.263 empresa-año, 11.565 empresas y 395 eventos.
Decisiones: último radicado por empresa-año, filtro de la cadena, años 2018-2024, activos > 0, recorte de extremos p1-p99,
mediana + indicador en margen y cobertura, eliminación de filas sin razones básicas y de los estados del año del evento en adelante (fuga).

**Entendimiento (`guia4_entendimiento.ipynb`; panel reconstruido de 60.266 empresa-año, 11.568 empresas y 396 eventos):**
- Prevalencia de 0,66 %; de 41 a 76 eventos por año (tasa de 0,43 % a 0,96 %) (t01, f01).
- Con evento frente a sin evento (medianas): apalancamiento 0,72 frente a 0,41; deuda financiera 0,21 frente a 0,003;
  efectivo 0,4 % frente a 2,2 %; ROA −0,5 % frente a 1,4 %. Todas con p < 0,001 (t02, f02).
- Subsectores: obras civiles 1,38 %, proveedores de materiales 1,33 %, proveedores de ingeniería y maquinaria 1,29 %,
  actividades especializadas 1,08 %, comercio de materiales 0,94 %, edificios 0,83 %, inmobiliarias 0,19 % (t04, f03).
- Tamaño: quintil de las más grandes 1,09 % frente a 0,40 %-0,69 % en los intermedios (t05, f03).
- K-medias (4 perfiles): el perfil endeudado reúne el 34 % de las observaciones y el **79 % de los eventos** (tasa 1,5 %) (t06).
- Variables más fuertes (AUC univariado): apalancamiento 0,74, ROA 0,73, deuda financiera 0,73, efectivo 0,70 (t07, f05).
- Sin redundancia: ningún par con |rho| > 0,7 (t08, f04); 6 de 9 componentes para el 80 % de la varianza (t10): no se reduce.
- Validación con origen móvil 2020-2024: AUC 0,83 y 49,4 % de los eventos en el 10 % más riesgoso; regla de apalancamiento 0,76 (t11).
- Las nueve técnicas de INFORMS con su uso y justificación (t12): se aplican ocho; la reducción de dimensiones se evalúa y se descarta.

**Conclusión para el encargado del proyecto:** los datos públicos tienen la calidad suficiente, una vez limpios, para anticipar
la insolvencia en la cadena de valor inmobiliaria con un año de anticipación; el riesgo se concentra en empresas endeudadas, con poco
efectivo y en subsectores de obra y proveedores. Limitaciones: prevalencia baja, fecha exacta de admisión solo para el 70 % de las
empresas en insolvencia y cortes publicados solo desde diciembre de 2019.

## Cómo reproducir

Desde `datos/`, en un computador personal (Supersociedades bloquea Colab):
1. `python -I scripts/descargar_fuentes.py .`, `scripts/descargar_conceptos_con_tilde.py .` y `scripts/bajar_caratula.py`.
2. `python -I scripts/descargar_cortes_insolvencia.py .` (baja los 44 cortes publicados a `crudos/bases_insolvencia/`).
3. Abrir y ejecutar `scripts/guia4_entendimiento.ipynb` (unos 3 minutos). En Colab funciona igual con la carpeta del repositorio en Drive.

El cuaderno usa los mismos 41 cortes de la Parte II. Hay tres archivos más publicados que no se usan para mantener las cifras:
un corte de 2019 sin fecha (`Base-Insolvencia.xlsx`, el único que separa el año de apertura del año del acuerdo), el primer
trimestre de 2022 y noviembre de 2026.
