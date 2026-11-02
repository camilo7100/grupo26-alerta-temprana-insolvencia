# Aprendizajes de la Guía 2 (insumo para la Guía 3 y el anteproyecto)

Resumen de lo investigado y probado entre el 24 y el 25 de octubre de 2026 para la Guía 2, cuando el proyecto se limitaba a constructoras e inmobiliarias (hoy es la opción A, todas las industrias). La entrega enviada está en `entregas/guia2/Guia2_Planteamiento_analytics.pdf`.

## 1. Decisión tomada y por qué
Se acotó la oportunidad A de la Guía 1 a la **idea 6: alerta temprana del deterioro financiero de constructoras e inmobiliarias** para la lista de vigilancia de un banco. El problema de negocio no cambia (pérdida y provisión de la cartera del sector constructor; patrocinador: VP de Riesgo). Las seis rutas se compararon con pruebas sobre datos reales:

| Ruta | Resultado de la prueba | Veredicto |
|---|---|---|
| Alerta temprana de constructoras e inmobiliarias | AUC 0,80; al revisar el 10 %, anticipa el 77 % de la deuda en riesgo [IC 57-91 %] frente al 31 % de un modelo tipo Altman [14-58 %] | **Elegida** |
| Valor de referencia de vivienda (IGAC) | Error mediano 52,4 % frente a 51,3 % de la mediana municipal | Descartada |
| Índice de riesgo hipotecario territorial | Correlación de rangos de 0,17 a 0,33 con la calidad de cartera de la Superfinanciera; estimar el nivel en municipios da R² 0,57 frente a 0,53 del promedio del departamento | Extensión futura |
| Pronóstico del deterioro hipotecario municipal | No supera a "repetir el último valor"; el 70 % de la varianza es nivel persistente del municipio, 7 % ciclo y 22 % ruido | Descartada |
| Riesgo físico (desastres UNGRD) sobre la cartera hipotecaria | Sin relación con el deterioro del año siguiente (p = 0,78) | Descartada |
| Embargo hipotecario por predio (IGAC) | AUC 0,77, pero la etiqueta es un proxy y los datos llegan solo a 2023 | Descartada |

## 2. Métricas: la distinción que pide el curso
- **Métrica de negocio (Guía 1):** pérdida y provisión de la cartera. Se descompone en submétricas por requerimiento (Parte I c.6): deuda en riesgo anticipada, eventos con alerta previa, alertas por evento, anticipación, oportunidad, cobertura y explicación.
- **Criterios de éxito del análisis (Parte II c):** métricas técnicas del modelo (AUC, AUC-PR, Brier y pendiente de calibración, PSI, comparación con Altman y Ohlson) más métricas subjetivas (utilidad de las explicaciones).
- **Métricas de desempeño del proyecto (paso 2 del CAP):** hitos, horas, costo, alcance y calidad de datos.
- **Regla de selección:** las métricas técnicas son condición mínima; entre los modelos que las cumplen, decide la métrica de negocio (deuda en riesgo anticipada). Evita el error que el ejemplo del curso marca como "no ok": elegir el modelo con "mejores resultados en la mayoría de las métricas".

## 3. Datos verificados (fuentes públicas)
| Fuente (id en datos.gov.co) | Contenido | Años y frecuencia | Cuidados |
|---|---|---|---|
| Supersociedades NIIF: situación financiera (pfdp-zks5), resultados (prwj-nzxa), carátula (6hqw-m3dm) | Formato largo concepto-valor (miles de pesos); la carátula trae CIIU, ciudad y estado | 2016-2025, anual (19.000 a 31.000 sociedades por año); 2025 publicado en julio de 2026 | Filas "Periodo Actual" y "Periodo Anterior"; duplicados por radicado (quedarse con el último); CIIU y ciudad solo desde 2020 |
| Supersociedades: base de procesos de insolvencia (Excel) | NIT, CIIU, ciudad, proceso, activo, pasivo, empleos, **solo año** de apertura | Corte mensual (julio de 2026: 5.603 procesos) | Solo procesos vigentes (sesgo de supervivencia): **archivar cada corte**. Solo el 49 % de los NIT aparece en los NIIF |
| Supersociedades: 10.000 empresas más grandes (6cat-2gcs) | Ingresos, activos, ciudad, CIIU | 2021-2025 | Respaldo |
| RUES (c82u-588k) | Matrícula, cancelación, CIIU, estado | Mensual | Fechas como texto; la cancelación no equivale a insolvencia |
| Superfinanciera: captaciones y colocaciones por municipio (u2wk-tfe3) | Saldo de vivienda y categorías A-E (suman exactamente el saldo), provisiones | Trimestral, 2006 a junio de 2026 | Códigos de departamento propios (no DANE); municipio = oficina, no inmueble; hay filas "TOTAL"; 2025: 137 billones, 4,5 % en C-E |
| Superfinanciera: tasas activas (w9zh-vetq) | Tasa y monto por producto, CIIU y municipio | Semanal | Consulta pesada |
| SNR: licencias urbanísticas (psyr-i7bp), actos registrales (3icx-ndrp), notariales (qktb-5f8m) | Licencias por curaduría (49 municipios); actos por departamento | 2018-2026 y 2021-2026; cuatrimestral | Licencia CC BY-ND |
| IGAC: registro de transacciones (7y2j-43cv) | 30,9 millones de anotaciones por folio | 2015-2023 | Una sola versión hasta hoy (abril de 2025), frecuencia declarada anual: no se sabe si se actualizará. Quiebre del valor en junio de 2021 |
| Minvivienda: subsidios asignados (h2yr-zfb2) | Hogares y valor por municipio y programa | 2003-2026, mensual | — |
| FNG: siniestros por municipio (uyn8-gj6s) y por CIIU (t3ws-gv3u) | Pagos por créditos no pagados | 2010-2026 | 2025 parece incompleto |
| UNGRD: emergencias (wwkg-r6te, rgre-6ak4, 2343-nuqp) | Eventos con viviendas destruidas y averiadas | 2019-2025 | Columnas distintas por año |
| DANE (ELIC, CEED, IPVN, FIVI, PIB departamental, GEIH) y Banco de la República (tasas, IPVU de 9 ciudades) | Ciclo y sector | Mensual a anual | FIVI con una fuente nueva desde el cuarto trimestre de 2024 |

**Números del universo:** 8.315 empresas con CIIU 4111, 4112, 6810 o 6820 en los NIIF; 5.002 empresas y 18.021 empresa-año con razones completas (2018-2024). Procesos de insolvencia 2017-2026: 346 en ese núcleo (169 con NIIF del año anterior) y 789 en los CIIU 41-43 y 68 (386 con NIIF previo).

## 4. Resultados preliminares que se usaron en la guía
- **Prueba fuera de tiempo** (entrenar hasta 2021, probar 2022-2024; 7.616 empresa-año, 60 eventos, prevalencia 0,79 %): AUC de 0,73 (apalancamiento), 0,78 (cuatro razones tipo Altman), 0,80 (logística con ocho razones) y 0,81 (árboles potenciados).
- **Al revisar el 10 % de las empresas:** eventos detectados de 28 %, 35 %, 43 % y 45 %, y deuda en riesgo anticipada de 18 %, 31 %, 77 % y 70 %, en el mismo orden. Sin las tres empresas más endeudadas, 63 % frente a 34 %.
- **Contexto territorial:** añadirlo no mejora de forma significativa (ΔAUC +0,009, IC −0,004 a +0,025).
- **Valor ilustrativo:** la deuda financiera de las empresas que entraron en insolvencia sumó 1,13 billones; identificar 46 puntos más equivale a ~521.000 millones. Con una pérdida dado el incumplimiento de 45 % y una mitigación de 20 % (supuestos), la pérdida evitada sería de ~47.000 millones en tres años para el sistema.
- **Ojo con el horizonte:** solo se conoce el año de apertura y los NIIF se publican a mediados del año siguiente. Por eso la guía define dos horizontes (t+1 y t+2) y la meta debe cumplirse también a dos años.

## 5. Riesgos identificados (insumo para la RBS y el AMEF de la Guía 3)
**Datos**
- Sesgo de supervivencia en la base de insolvencia.
- Solo se conoce el año de apertura (riesgo de alerta tardía).
- Pocos eventos, con intervalos amplios.
- Cobertura limitada a quienes reportan a la Supersociedades.
- Errores en el cruce por NIT y en la homologación a DIVIPOLA.
- Cambios de formato o de columnas en los portales.
- El IGAC podría no actualizarse; la serie del FIVI tiene un quiebre.

**Modelo**
- Sobreajuste.
- Fuga de información.
- Mala calibración.
- Inestabilidad entre años.
- Variables no defendibles o con sesgo territorial.
- Retadores complejos sin ganancia real.

**Negocio y organización**
- El comité no adopta la herramienta.
- Exceso de alertas.
- La deuda pública no es la exposición de un banco.
- La pérdida dado el incumplimiento no está verificada.
- No hay acceso a datos internos.

**Proyecto**
- Ocho semanas y 320 horas.
- Dependencia de una sola persona en la modelación.
- Aprobación tardía del equipo.
- Cambios de alcance.

**Legal y regulatorio**
- Licencias (BY-SA y BY-ND).
- Uso de datos de empresas identificadas.
- Explicabilidad exigible por un comité o un supervisor.

**Entorno**
- La crisis del sector y el fin de Mi Casa Ya pueden cambiar las relaciones históricas (riesgo de deriva); se convierte en prueba de estrés.

## 6. Literatura clave (verificada por resumen o página oficial; abrir el texto antes de citar cifras nuevas)
- **Práctica bancaria y regulación:** EBA/GL/2020/06 (sección 8: indicadores de alerta temprana y listas de vigilancia); BCE (2017), guía de préstamos dudosos, sección 3.6; SARC, numeral 1.3.2.3.2 (seguimiento con información financiera del deudor; Circular Externa 22 de 2008); SIAR (Circular Externa 018 de 2021); NIIF 9 y su criterio de aumento significativo del riesgo; McKinsey (2012), con reducciones de provisiones de 10 % a 20 %; SR 11-7 (validación).
- **Recientes, de menos de 5 años:**
  - Machado, Chen y Osterrieder (2025), sistema de alerta temprana en un banco neerlandés: el bosque aleatorio evitó el 67,6 % de los casos con pérdida.
  - Caicedo Carrero y Roque (2025), Revista CEA: 734 constructoras colombianas con el modelo de Zavgren; más del 80 % en zona de quiebra.
  - Elgamal y Hosny (2025): con variables macro, 87,3 % de acierto.
  - Kristanti et al. (2023), constructoras de Indonesia con redes neuronales.
  - Cascarino et al. (2022), Banco de Italia: la liquidez y el endeudamiento pesan más en malas condiciones.
  - Fuster et al. (2022) y Sirignano et al. (2021), sobre aprendizaje automático e hipotecas.
  - Banco de la República (2025): mora de la construcción residencial sobre su promedio de cinco años.
- **Clásicos de método:** Altman (1968); Ohlson (1980); Shumway (2001); Jones, Johnstone y Wilson (2017); Barboza, Kimura y Altman (2017); Lessmann et al. (2015); Verbraken et al. (2014); Roberts et al. (2017); Fay-Herriot, Rao y Molina (estimación para áreas pequeñas).
- **Riesgo hipotecario (para la extensión territorial):** Foote, Gerardi y Willen (2008), doble disparador; Deng, Quigley y Van Order (2000); Campbell y Cocco (2015); Elul et al. (2010); Carranza (2011), sobre Colombia; Louzis, Vouldis y Metaxas (2012) y Conto-López et al. (2019): la cartera hipotecaria es la menos sensible a la macro.
- **Contexto 2026 (prensa, citar con cuidado):**
  - Camacol: ventas de vivienda nueva −33,6 % frente a 2022 (doce meses a mayo de 2026).
  - Mi Casa Ya: de ~59.000 subsidios por año a 250 en lo corrido de 2026.
  - DANE: licencias de vivienda −10,9 % en agosto de 2026.

## 7. Pendientes
1. Aplicar el cuestionario de Kano a 3 a 5 profesionales de riesgo y ajustar las Tablas A2 y A3.
2. Empezar ya el archivo mensual de la base de insolvencia de la Supersociedades.
3. Verificar en la fuente primaria:
   - la pérdida dado el incumplimiento del modelo de referencia comercial (Anexo 3 del Capítulo II);
   - el texto vigente del numeral 1.3.2.3.2 del SARC;
   - las cifras de Camacol y del informe del Banco de la República de abril de 2025;
   - la Circular 015 de 2025 sobre riesgo climático.
4. Calcular el Z″ de Altman original y el O-score para la línea base formal.
5. Para la Guía 3: construir la RBS y el AMEF con los riesgos de la sección 5 (formato del curso en Coursera: Recursos, "Formatos RBS y AMEF (Guía 3)").
6. Para el anteproyecto: cronograma con fechas calendario, entregables por fase y holguras (la retroalimentación de la Guía 1 lo pidió).
