# Definición vigente del proyecto (opción A)

Actualizado el 1 de noviembre de 2026 (incluye el hallazgo de la fecha de admisión). Lo que aquí dice "propuesta" aún no lo ha cerrado el equipo.

## 1. Problema de negocio
- **Patrocinador:** vicepresidencia de Riesgo de un banco colombiano (escenario de referencia; no se usan datos internos).
- **Dolor:** pérdida y provisiones de la cartera comercial por empresas que entran en insolvencia sin que el banco lo
  anticipe. El seguimiento actual se apoya en estados financieros anuales, revisiones periódicas y la mora observada.
- **Tamaño** (Superintendencia Financiera, `u2wk-tfe3`, total nacional, junio de 2026):
  - cartera total: 767 billones de pesos;
  - cartera comercial: 414 billones;
  - cartera comercial en categorías C a E: 21,4 billones (5,2 %; 5,8 % en junio de 2025 y 5,9 % en junio de 2024).
- **Pregunta de negocio:** ¿cómo priorizar la revisión de la cartera comercial para actuar antes de que una empresa entre
  en insolvencia y así reducir la pérdida esperada?

## 2. Problema de analytics y solución
- **Unidad:** empresa-año.
- **Variable objetivo:** admisión a un proceso de insolvencia (base de Supersociedades) en el año t+1, con la **fecha del
  auto de admisión** (desde el corte de octubre de 2026). El campo de año de la base no sirve solo: en las
  reorganizaciones en ejecución es el año del acuerdo, en promedio 1,3 años después de la admisión.
- **Variables:** razones financieras NIIF del año t:
  - apalancamiento, liquidez, efectivo, ganancias acumuladas y deuda financiera sobre activos;
  - tamaño;
  - ROA, margen operativo y cobertura de intereses;
  - más indicadores de dato faltante.
- **Modelos preseleccionados (23 nov 2026, retroprueba sin fuga):** candidato principal, árboles potenciados con SHAP (único
  que cumple las tres metas; falta recalibrarlo); alternativa explicable, logística regularizada en tiempo discreto
  (Shumway, 2001). Líneas base: Z″ de Altman, O-score de Ohlson y regla de apalancamiento. Si la recalibración de los árboles
  no deja la pendiente entre 0,8 y 1,2, la logística pasa a ser el principal. Detalle: `docs/anteproyecto/anteproyecto_borrador.md`, secciones 6 y 7.
- **Validación:** origen móvil. Se entrena con todos los años anteriores y se prueba en cada año de 2020 a 2024.
- **Producto:** lista de vigilancia anual con puntaje, nivel de alerta y explicación de las razones que más pesan.
- **Arquitectura en dos capas:**
  1. **Puntaje anual:** con los NIIF; es el núcleo validado.
  2. **Disparadores públicos más frecuentes:** base de insolvencia mensual, SECOP II y RUES, evaluados como hipótesis
     secundaria con la misma regla de origen móvil.
- **Fecha de la alerta:** fecha de radicación de los estados financieros (el prefijo del radicado es t+1), no
  `fecha_corte`. Esto evita la fuga de información señalada en la Guía 2.

## 3. De la alerta a la decisión (propuesta, responde al comentario 3 de la Guía 2)
| Nivel | Decisión que dispara | Indicador para comparar con el proceso actual |
|---|---|---|
| Alto | Revisión extraordinaria del crédito; pedir estados intermedios; congelar o reducir cupos no usados; exigir garantías o covenants; evaluar reclasificación y provisión (aumento significativo del riesgo, NIIF 9) | Días de anticipación frente a la mora; pérdida realizada; migración de calificación |
| Medio | Seguimiento reforzado; revisión en el siguiente comité | Tasa de alertas confirmadas; costo de revisión por alerta |
| Bajo | Proceso normal | — |

**Cómo se demuestra la mejora:**
- **Retroprueba con origen móvil:** cuánta deuda en riesgo y cuántos eventos marca la lista frente a la regla simple.
- **Escenarios de pérdida evitada:** fracción mitigable de 10 %, 20 % y 30 %, con pérdida dado el incumplimiento entre
  30 % y 60 %.
- **Implementación medible:** modo sombra de 6 a 12 meses y luego piloto con grupo de control (campeón contra retador).

## 4. Métricas
- **Negocio:** pérdida esperada de la cartera = probabilidad de incumplimiento × pérdida dado el incumplimiento ×
  exposición. Submétricas: deuda en riesgo anticipada, eventos con alerta previa, alertas por evento, días de anticipación.
- **Técnicas:** son condición mínima. Entre los modelos que las cumplen, decide la métrica de negocio.
  - AUC y AUC-PR;
  - eventos capturados al revisar el 10 %;
  - Brier y pendiente de calibración;
  - PSI (estabilidad).
- **Meta de M1:** fijada con origen móvil completo en la cadena (comentario 4 de la Guía 2): 10 puntos o más sobre la regla
  de apalancamiento (67 %, mediana anual 2020-2024) y 20 sobre el Z″ de Altman (49 %). Candidato: 83 %. Se usa la mediana
  porque la deuda de un año puede depender de una sola empresa.
- **Del proyecto:** hitos, horas, alcance y calidad de datos.

## 5. Resultados de viabilidad (comentario 1 de la Guía 2)
- **Procesos de insolvencia 2017-2026:** 5.249, de los cuales 1.802 tienen estados financieros del año previo.
  - Por macrosector: servicios 452, comercio 419, manufactura 381, construcción 310, agropecuario 117, transporte 67 y
    minería 55.
- **Universo:** entre 19.000 y 31.000 empresas reportan NIIF cada año.
- **Con la etiqueta corregida** (fecha de admisión): 1.059 eventos, AUC 0,85 y 56 % de los eventos al revisar el 10 %.
  Con la etiqueta original eran 1.531 eventos, AUC 0,83 y 48 %; el 62 % de esos eventos ya estaba admitido en el año
  de sus estados.
- **Validación:** tabla por año en `datos/LEEME_DATOS.md`.
- **Subcaso de construcción:** el modelo de todas las industrias evaluado en CIIU 41-43 y 68 (continuidad con la Guía 2).

## 6. Riesgos principales (insumo para la RBS y la AMEF de la Guía 3)
El registro completo y vigente, con 23 riesgos valorados con la AMEF, el plan de respuesta y la matriz de probabilidad
e impacto, está en `docs/riesgos.md`. Los cuatro riesgos altos son 1.1.1, 1.1.2, 2.1.1 y 3.1.1. Resumen:
Los comentarios del evaluador son, en sí mismos, riesgos de nivel 3 con RPN alto:
- **Datos:**
  - sesgo de supervivencia: el 14,5 % de los procesos sale de la base en dos años (aperturas de 2023: −39 %);
  - etiqueta tardía: el año de la base mide el acuerdo, no la admisión, en el 56 % de los procesos;
  - cruce por NIT parcial (49 %);
  - empresas que dejan de reportar;
  - cambios de formato del portal.
- **Calidad del modelo:**
  - fuga de información por fecha de publicación;
  - desbalance de clases (prevalencia cercana al 1 %);
  - heterogeneidad entre sectores;
  - inestabilidad entre años.
- **Desfase de la información anual:** la alerta llega tarde porque los estados se radican al año siguiente. Acción:
  alinear con la radicación, usar disparadores frecuentes y declarar los datos internos como mejora del piloto.
- **Cobertura parcial de SECOP (19 %):** se usa como señal adicional, no como requisito.
- **Entregables:** que la mejora no se traduzca en pérdida evitada; meta de M1 inestable.
- **Tiempo y gente:** ocho semanas; dependencia de una persona en la modelación.
- **Legal:** licencias de datos abiertos; empresas identificadas; explicabilidad ante comité y supervisor.
- **Acciones para los RPN altos:**
  - etiqueta con la fecha del auto de admisión;
  - unir los cortes mensuales desde julio de 2024 y archivar los nuevos;
  - fecha de radicación como fecha de alerta;
  - retroprueba con origen móvil;
  - protocolo de modo sombra.

Lista ampliada en `docs/aprendizajes_guia2.md` (sección 5).

## 7. Sustento académico y normativo (verificar el texto antes de citar cifras nuevas)
- **Valor económico de un mejor modelo:**
  - Stein (2005), *Journal of Banking & Finance* 29(5), 1213-1236: poder del modelo (ROC), precio y utilidad del crédito.
  - Blöchlinger y Leippold (2006), *Journal of Banking & Finance* 30(3), 851-873: beneficio económico de un modelo con
    mayor poder discriminante.
  - Verbraken et al. (2014): beneficio máximo esperado.
- **Evidencia de sistemas de alerta temprana:**
  - Machado, Chen y Osterrieder (2025), banco neerlandés: se evitó el 67,6 % de los casos con pérdida.
  - McKinsey (2012): un mejor monitoreo redujo provisiones entre 10 % y 20 %.
- **Método:** Altman (1968); Ohlson (1980); Shumway (2001); Jones, Johnstone y Wilson (2017); Barboza, Kimura y Altman
  (2017); Lessmann et al. (2015).
- **Regulación:**
  - EBA/GL/2020/06, sección 8 (indicadores de alerta temprana y listas de vigilancia);
  - BCE (2017), guía de préstamos dudosos;
  - SARC, numeral 1.3.2.3.2;
  - NIIF 9 (aumento significativo del riesgo);
  - SR 11-7 (validación de modelos).
- **Pérdida dado el incumplimiento de referencia:** recuperación de 68,7 centavos por dólar en 1,7 años (Banco Mundial,
  *Doing Business 2020*, Bogotá; serie descontinuada). Implica cerca de 31 %; usar con sensibilidad entre 30 % y 60 %.

## 8. Limitaciones declaradas
Los datos internos del banco no son públicos y quedan como trabajo futuro y parte del kit de réplica:
- comportamiento de pago;
- uso de cupos;
- saldos;
- centrales de riesgo;
- estados intermedios que exige el contrato de crédito.

Según la literatura (Elul et al., 2010; Machado et al., 2025), son las señales mensuales más fuertes.

## 9. Próximos pasos
1. **Guía 3 (hoy):** RBS de tres niveles y AMEF con RPN, a partir de la sección 6.
2. **Guía 4 (15 de noviembre):** calidad y limpieza de datos. Insumos ya identificados:
   - duplicados por radicado;
   - nombres de concepto dañados;
   - cambios de concepto en 2015-2016;
   - recorte de atípicos (p1-p99);
   - indicadores de faltante;
   - cruce por NIT.
3. **Calibración:** calcular el Z″ de Altman y el O-score de Ohlson como línea base formal.
4. **Archivo de insolvencia:** empezar el archivo mensual de la base de insolvencia.
5. **Anteproyecto final (25 de noviembre):** cronograma con fechas calendario, entregables por fase y holguras.
