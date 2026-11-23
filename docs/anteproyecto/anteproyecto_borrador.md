---
title: "Sistema de alerta temprana de insolvencia para la cartera comercial de la cadena de valor inmobiliaria"
subtitle: "Anteproyecto. Gerencia de Proyectos de Analytics, Maestría en Inteligencia Analítica de Datos, Universidad de los Andes"
author: "Grupo 26: Diana Marcela, Miguel Ángel, Pablo y Camilo Ruiz"
date: "25 de noviembre de 2026"
lang: es
---

> **Por completar: Diana Marcela (portada y resumen).** Portada con universidad, curso, título, integrantes con nombre
> completo, tutor y fecha. Resumen de 150 a 200 palabras escrito al final: problema (pérdida por insolvencia detectada
> tarde en la cartera de la cadena de valor inmobiliaria), solución (lista de vigilancia anual con datos públicos),
> resultados de la retroprueba (sección 7), beneficio esperado (sección 10) y plan (sección 11). Sin nombrar las guías del
> curso. Tabla de contenido automática.

# 1. Introducción y problema de negocio

> **Por completar: Diana Marcela (2 a 3 páginas).** Rúbrica de la carta del proyecto: contexto y necesidades de la compañía
> (40 %), métricas de éxito (15 %), métricas de desempeño del proyecto (10 %), recursos y limitantes (15 %) y planificación
> (10 %). Retroalimentación que hay que aplicar aquí:
>
> - **Al menos una cifra pública del tamaño del problema**, separando lo público de lo supuesto del banco: cartera comercial de
>   414 billones de pesos, 21,4 billones (5,2 %) en categorías C a E a junio de 2026 (Superintendencia Financiera,
>   `u2wk-tfe3`; `docs/proyecto.md`, sección 1); mora de la construcción residencial sobre su promedio de cinco años
>   (Banco de la República, 2025); ventas de vivienda nueva 33,6 % menores que en 2022 (Camacol).
> - **Historia del alcance contada como decisión, no como cambio silencioso:** la plataforma de riesgo del crédito
>   constructor (cuatro componentes) se acotó a la alerta temprana porque fue la única con resultado observable y datos
>   suficientes (valor de referencia con error mediano de 52,4 %, igual a la mediana municipal); luego, por control de cambios,
>   se pasó de constructoras e inmobiliarias a la **cadena de valor inmobiliaria** (más proveedores de la obra). Todas las
>   industrias **no** forman parte del alcance: queda como solicitud de cambio para una fase posterior (ver sección 5).
> - **Pregunta de negocio** (una sola, la misma en todo el documento): ¿cómo priorizar la revisión de la cartera comercial de
>   la cadena de valor inmobiliaria para actuar al menos un año antes de que una empresa entre en insolvencia y así reducir la
>   pérdida esperada, con una capacidad de revisión limitada?
> - **Métricas con línea base y meta cerradas** (nada "por levantar con el banco"): usar la Tabla 2 de la sección 2, que ya
>   tiene líneas base medidas con la retroprueba y el umbral de alerta (lista del 10 %).
> - Patrocinador (vicepresidencia de riesgo), interesados, CTQ y beneficios: tomar la carta del proyecto y actualizarla.

# 2. Planteamiento del problema de analytics

**Del qué al cómo.** El banco hoy detecta el deterioro de una empresa cuando aparece la mora o la solicitud de insolvencia, y
su seguimiento depende de estados financieros anuales revisados uno a uno. La pregunta de negocio (sección 1) se traduce en
una pregunta analítica de **clasificación con horizonte de un año**: *con los estados financieros públicos del año t, ¿qué
probabilidad tiene cada empresa de la cadena de ser admitida a un proceso de insolvencia en el año t+1, y cuáles conviene
revisar primero si el comité solo puede revisar una de cada diez?*

- **Unidad de análisis:** empresa-año de las sociedades de la cadena de valor inmobiliaria que reportan estados NIIF a la
  Superintendencia de Sociedades (CIIU 41, 42, 43 y 68, más 16 actividades de proveedores de la obra).
- **Variable objetivo:** admisión a un proceso de insolvencia en t+1, con la **fecha del auto de admisión** (no el año del
  acuerdo, que llega en promedio 1,3 años después).
- **Variables:** nueve razones financieras del año t (apalancamiento, liquidez, efectivo, ganancias acumuladas, deuda
  financiera, tamaño, ROA, margen operativo y cobertura de intereses) más dos indicadores de dato faltante.
- **Fecha de la alerta:** la de radicación de los estados (en t+1), para no usar información que el banco no tendría.
- **Producto:** una **lista de vigilancia anual** con el puntaje de cada empresa, su nivel de alerta y los tres factores que
  más pesan en él.

**Requerimientos priorizados.** Los requerimientos se clasificaron con el modelo de Kano y se priorizaron por viabilidad e
impacto. La Tabla 1 resume qué se busca potenciar, disminuir, mantener o ignorar.

*Tabla 1. Requerimientos del usuario y tratamiento*

| Tratamiento | Requerimientos | Cómo se mide |
|---|---|---|
| Potenciar | Deuda en riesgo anticipada (U1); insolvencias con alerta previa (U2); explicación de cada alerta (B1) | M1, M2 y porcentaje de alertas con sus tres factores |
| Disminuir | Exceso de alertas (R1); opacidad del puntaje (R2); inestabilidad (R3) | M3 (alertas por evento), PSI |
| Mantener | Cobertura de quienes reportan (B2); validación fuera de tiempo y reproducibilidad (B3); solo datos públicos con licencia (B4) | Cobertura, retroprueba de origen móvil, instructivo reproducible |
| Ignorar en esta fase | Recálculo mensual, lenguaje o nube, diseño gráfico (indiferentes); contexto del mercado de vivienda (no aportó en la prueba) | — |

**Cómo los resultados responden la pregunta de negocio.** La cadena que une el modelo con la pérdida es explícita y cada
eslabón tiene su indicador (Tabla 2):

1. El modelo **ordena** a las empresas por probabilidad de insolvencia a doce meses.
2. El comité revisa el **10 % más riesgoso** (unas 930 empresas de la cadena al año; para un banco con el 12 % de la cartera,
   unas 110 de sus clientes): esa es la capacidad de revisión y el umbral de alerta.
3. Cada nivel de alerta dispara una **decisión concreta**: en el nivel alto, revisión extraordinaria, estados intermedios,
   congelar cupos no usados, pedir garantías o covenants y evaluar el aumento significativo del riesgo (NIIF 9); en el medio,
   seguimiento reforzado; en el bajo, el proceso normal.
4. Actuar un año antes reduce la **exposición** y la **pérdida dado el incumplimiento** de las empresas que efectivamente caen.
   La pérdida evitada se estima como *deuda en riesgo anticipada × participación del banco × pérdida dado el incumplimiento ×
   fracción mitigable × adopción* (sección 9).
5. La mejora se demuestra **frente al proceso actual** (aproximado por la regla de apalancamiento que usa el seguimiento
   tradicional) y, en la implementación, con un **modo sombra** y un **piloto con grupo de control**.

*Tabla 2. Métricas de negocio, líneas base medidas y metas (retroprueba 2020-2024 de la cadena, sin fuga)*

| Métrica | Línea base: proceso actual (regla de apalancamiento) | Meta | Resultado del candidato |
|---|---|---|---|
| M1. Deuda en riesgo anticipada (mediana anual) | 67 % | Línea base + 10 puntos y por encima del Z″ de Altman + 20 | 83 % |
| M2. Insolvencias con alerta previa (lista del 10 %) | 31 % | 45 % o más | 56,5 % |
| M3. Alertas revisadas por insolvencia capturada | 55 | 32 o menos | 30,4 |
| M4. Anticipación | Se detecta con la mora | 12 meses desde la radicación | 12 meses (por diseño) |
| M5. Oportunidad de actualización | No existe | 30 días después de la publicación de los estados | Se mide en la implementación |
| M6. Cobertura y explicación | No existe | 95 % de quienes reportan; 100 % de alertas con sus tres factores | Se mide en la construcción |

**Recursos (detalle).** El proyecto tiene dos etapas con recursos distintos (Tabla 3). La etapa de construcción no requiere
desembolsos porque usa datos públicos, software libre y equipos propios; la implementación en el banco sí, y su costo entra en
el estudio financiero de la sección 9.

*Tabla 3. Recursos por etapa*

| Recurso | Construcción (siguiente curso, 8 semanas) | Implementación en el banco (12 meses) |
|---|---|---|
| Personas | 4 integrantes, 10 h por semana cada uno (320 h): gerencia y negocio; datos; modelación y validación; beneficios y documentación. Tutor y un experto en riesgo (4 h) | Líder funcional de riesgo, analista de modelos (0,5 de tiempo completo), ingeniero de datos, validación independiente, tecnología |
| Datos | NIIF y carátula de Supersociedades (datos.gov.co), 44 cortes de la base de insolvencia, CIIU de la carátula | Los mismos, más datos internos: exposición, mora, uso de cupos, garantías |
| Tecnología | Python (pandas, scikit-learn, SHAP), Git y GitHub, parquet (menos de 5 GB), Colab o equipos propios | Integración con el sistema de seguimiento de cartera y tablero para el comité |
| Presupuesto | $0 de desembolso; esfuerzo valorado en 21,1 millones (320 h a $60.000 más 10 % de contingencia) | Inversión de 380 millones y operación de 150 millones al año (Anexo D) |
| Tiempo | 8 semanas con 16 h de holgura | 3 meses de integración, 6 de modo sombra y 3 de piloto |

**Planteamiento.** Con el fin de reducir la pérdida esperada de la cartera comercial de la cadena de valor inmobiliaria, la
vicepresidencia de riesgo requiere una lista de vigilancia que identifique, con un año de anticipación y una capacidad de
revisión del 10 % de las empresas, las que tienen mayor probabilidad de ser admitidas a un proceso de insolvencia. Se construye
con estados financieros y procesos de insolvencia públicos de la Superintendencia de Sociedades, en un panel empresa-año
2018-2024; se estima la probabilidad con modelos supervisados validados fuera de tiempo y se elige el que, cumpliendo los
criterios técnicos, anticipe más deuda en riesgo con no más de 32 alertas por insolvencia capturada.

# 3. Estado del arte

La predicción de la quiebra empresarial empezó con modelos de razones financieras de un solo periodo: el análisis
discriminante de Altman (1968), reformulado para empresas no manufactureras y mercados emergentes con el Z″ (Altman, 1995), y
la regresión logística de Ohlson (1980). Shumway (2001) mostró que tratar el panel empresa-año como un modelo de riesgo en
tiempo discreto (una logística sobre todas las observaciones) corrige el sesgo de usar un solo año por empresa; es la base del
modelo explicable de este proyecto. Desde entonces, la comparación entre estadística clásica y aprendizaje automático favorece
a los métodos de árboles fuera de muestra (Barboza, Kimura y Altman, 2017; Jones, Johnstone y Wilson, 2017; Moscatelli et
al., 2019), con la advertencia de evaluarlos con métricas de negocio y no solo de exactitud (Lessmann et al., 2015; Verbraken et
al., 2014).

*Tabla 4. Trabajos recientes y su aporte al proyecto*

| Trabajo | Método y hallazgo | Aporte al proyecto |
|---|---|---|
| Machado, Chen y Osterrieder (2025) | Alerta temprana para clientes comerciales de un banco neerlandés; ocho algoritmos; bosque aleatorio con SHAP; se evitó el 67,6 % de los casos con pérdida | La lista de vigilancia como unidad de decisión; métricas de anticipación y precisión |
| Cascarino, Moscatelli y Parlapiano (2022) | Árboles explicables para el incumplimiento de empresas italianas; liquidez y endeudamiento pesan más en malas condiciones | Explicación por empresa (SHAP) como requisito del comité |
| Caicedo Carrero y Roque (2025) | Modelo de Zavgren en 734 constructoras colombianas (2018-2022): más del 80 % en zona de quiebra | Los modelos genéricos no discriminan en construcción: hace falta reestimar |
| Stein (2005); Blöchlinger y Leippold (2006) | El poder discriminante de un modelo tiene valor económico medible en precio y pérdida | Base del estudio financiero (sección 9) |
| EBA (2020), BCE (2017), Superfinanciera (SARC) | Los supervisores esperan indicadores de alerta temprana y listas de vigilancia | Justificación regulatoria del producto |

**Vacío que aborda el proyecto.** No se encontró, para la cadena de valor inmobiliaria en Colombia, un sistema que combine
estados financieros públicos, validación fuera de tiempo sin fuga, una métrica de negocio con capacidad de revisión fija y un
plan de monitoreo y recalibración.

# 4. Datos: fuentes, calidad, preparación y entendimiento

> **Por completar: Miguel Ángel (3 a 4 páginas, con las tablas de calidad y limpieza que hizo Diana).** Es la parte con
> más peso de las guías anteriores (24 puntos). Se resume el informe de calidad y preprocesamiento (que sacó 100 %) aplicando
> sus cuatro correcciones:
>
> 1. **Tabla de calidad:** separar *claridad* y *formato* en dos filas, cada una con su evaluación y su conclusión.
> 2. **Una sola cifra de recorte:** 1 % por cola en cada razón; en el panel completo son **603 valores por cola y por razón**
>    (1 % de 60.266). Borrar el 636.
> 3. **Sin fuga en la limpieza:** decir que los percentiles de recorte y las medianas de imputación ahora se calculan **solo
>    con los años de entrenamiento** de cada ventana y se aplican a la de prueba, y que al hacerlo el AUC cambió menos de
>    0,001 (sección 7). Esto cierra el comentario del evaluador.
> 4. **Anexo B:** tabla de calidad por fuente y dimensión y tabla de limpieza paso a paso (filas, empresas y eventos).
>
> Contenido mínimo: fuentes y granularidad (NIIF anual por empresa; 41 cortes mensuales de insolvencia; carátula con
> CIIU); calidad (completitud, consistencia, claridad, formato, concordancia con el problema); los 10 pasos de limpieza
> hasta el panel de **60.266 empresa-año, 11.568 empresas y 396 eventos** (nota: el informe anterior decía 60.263 / 11.565 /
> 395; usar la cifra reproducible); entendimiento con una o dos figuras (`docs/guia4/figuras/f02` y `f03`): prevalencia de
> 0,66 %, perfil de las empresas con evento (apalancamiento 0,72 frente a 0,41; efectivo 0,4 % frente a 2,2 %), riesgo por
> subsector (obras civiles 1,38 %, inmobiliarias 0,19 %), el perfil endeudado con el 79 % de los eventos y las variables más
> fuertes. Cerrar con lo que el preprocesamiento obligó a iterar (etiqueta por fecha de admisión, unión de cortes,
> cobertura parcial del 32,7 %). Fuente de todo: `docs/guia4/LEEME_GUIA4.md` y el informe entregado en Drive.

# 5. Riesgos del proyecto

> **Por completar: Pablo (1,5 a 2 páginas).** Resumen de la RBS y la AMEF (`docs/riesgos.md`), con la tabla de los riesgos
> altos y su plan de respuesta. Aplicar la retroalimentación de riesgos:
>
> 1. **Cambio de alcance explícito:** una tabla corta de control de cambios. CC-01 (aprobado): de constructoras e
>    inmobiliarias a la cadena de valor inmobiliaria, por número de eventos y porque los proveedores tienen la tasa más alta.
>    CC-02 (propuesto, no aprobado): todas las industrias, solo para entrenar si en la construcción faltan eventos; ligado al
>    riesgo 7.2.1.
> 2. **Separar lo que cabe en la construcción de lo posterior:** la validación bancaria (8.1.1) y el modo sombra (3.1.1) son de
>    la implementación (sección 11), y se declaran como limitación de la etapa académica.
> 3. **Detección coherente con la escala:** 1.2.3 y 1.2.4 suben a 9-10 o se describe el control que detecta la falla.
>
> Actualizar con lo que ya se cerró: la fuga por fecha (2.1.1) y la etiqueta tardía (1.1.1) ya tienen su acción aplicada; el
> cambio de régimen (2.2.2) se materializó en 2024 y la carta de control lo detectó (sección 8).

# 6. Enfoque analítico y preselección de modelos

**Enfoque.** El problema es **predictivo**: se necesita anticipar un evento futuro (la admisión a insolvencia en t+1) para
decidir hoy a quién revisar. El análisis **descriptivo** ya se hizo en la preparación de los datos (prevalencia, perfiles,
segmentos) y sirve para fijar líneas base y explicar resultados; el **diagnóstico** se cubre con la explicación de cada alerta
(qué razones la producen); el componente **prescriptivo** se limita a una regla de decisión, no a un modelo de optimización:
el tamaño de la lista se fija por la capacidad de revisión y se ajusta con la curva de captura frente a alertas por evento
(Figura 1). Un enfoque prescriptivo completo (por ejemplo, asignar acciones por empresa minimizando la pérdida esperada)
requiere datos internos de exposición y garantías, y queda como siguiente nivel.

**Factores de selección del método.** Se eligieron métodos que cumplen cuatro condiciones: (i) **exactitud en eventos raros**
(0,66 % de prevalencia, 41 a 64 eventos por año de prueba), (ii) **relevancia** frente a la decisión (ordenar con capacidad
fija), (iii) **explicabilidad** ante el comité y el supervisor (requerimiento básico B1; SARC y SR 11-7) y (iv) **viabilidad**
con el número de eventos (se descartan las redes profundas).

*Tabla 5. Modelos preseleccionados*

| Papel | Modelo | Por qué |
|---|---|---|
| Candidato principal | Árboles potenciados por gradiente (profundidad 3, 300 iteraciones, pesos balanceados) con explicación SHAP | Captura relaciones no lineales entre razones (Barboza et al., 2017; Jones et al., 2017); en la retroprueba es el único que cumple las tres metas de negocio y el más estable en 2024 |
| Alternativa explicable | Regresión logística regularizada de riesgo discreto (Shumway, 2001) | Coeficientes que el comité lee directamente; anticipa más deuda en la mediana (89 %); campeón de respaldo y referencia de validación |
| Líneas base | Z″ de Altman (1995), O-score de Ohlson (1980) con sus coeficientes originales y regla de apalancamiento | Representan la práctica actual y la literatura clásica; miden la mejora |

**Cómo se elige el modelo final.** Las métricas técnicas son condición mínima y la de negocio decide (Verbraken et al., 2014):
entre los modelos que cumplen los criterios técnicos (Tabla 7), gana el que maximiza la deuda en riesgo anticipada (M1) con no
más de 32 alertas por evento (M3) y con explicaciones que los expertos califiquen con al menos 4 sobre 5. La retroprueba de la
sección 7 ya permite preseleccionar; la decisión final se toma en la construcción, con el año 2025 como prueba adicional.
Hay una condición: los árboles ordenan mejor, pero sus probabilidades todavía no están bien calibradas (pendiente de 0,52). Si
la recalibración isotónica no la lleva al rango de 0,8 a 1,2, la logística pasa a ser el modelo principal y los árboles quedan
como retador.

# 7. Ejecución: construcción, evaluación y métricas

**Partición de los datos.** Por ser datos de panel con dependencia temporal, no se usa una partición aleatoria (Roberts et al.,
2017). Se usa **origen móvil**: para cada año de prueba t entre 2020 y 2024 se entrena con todos los años anteriores y se
evalúa en t, que es exactamente como operará el banco. En la construcción se agrega una **ventana de validación** (el último
año de entrenamiento) para ajustar hiperparámetros y el umbral, y 2025 queda como **prueba final** intocada.

**Corrección de fuga en la preparación.** El recorte de extremos (percentiles 1 y 99) y la imputación con la mediana se
calculan **dentro de cada ventana, solo con los años de entrenamiento**, y se aplican sin cambios al año de prueba. Se comparó
con el procedimiento anterior (estadísticas de todo el panel): el AUC cambia como máximo 0,0008 y la captura no cambia, así
que las conclusiones previas se sostienen, ahora sin fuga.

**Métricas y para qué sirve cada una.**

- **Discriminación:** AUC (orden general) y AUC-PR (más informativa con eventos raros; su referencia es la prevalencia).
- **Negocio:** captura en la lista del 10 % (M2), alertas por insolvencia capturada (M3) y deuda en riesgo anticipada (M1).
- **Calibración:** Brier frente a la tasa base y pendiente de calibración (ideal 1), después de recalibrar con Platt dentro
  del entrenamiento; necesaria para usar la probabilidad en la pérdida esperada.
- **Estabilidad:** PSI del puntaje entre entrenamiento y prueba (alerta en 0,10; acción en 0,25).
- **Incertidumbre:** intervalos del 95 % por remuestreo de empresas-año dentro de cada año (400 réplicas).

*Tabla 6. Retroprueba de origen móvil 2020-2024 sin fuga (cadena de valor inmobiliaria; 396 eventos en 7 años, 271 en los años de prueba)*

| Modelo | AUC [IC 95 %] | AUC-PR | Captura en el 10 % [IC 95 %] | Alertas por evento | M1 mediana |
|---|---|---|---|---|---|
| Árboles potenciados (candidato) | 0,857 [0,836-0,877] | 0,068 | 56,5 % [51,0-62,8] | 30,4 | 83 % |
| Logística regularizada (alternativa) | 0,832 [0,809-0,854] | 0,054 | 49,1 % [43,4-55,1] | 35,0 | 89 % |
| Regla de apalancamiento (proceso actual) | 0,760 | 0,029 | 31,0 % | 55,3 | 67 % |
| O-score de Ohlson | 0,731 | 0,016 | 27,7 % | 62,0 | 10 % |
| Z″ de Altman | 0,723 | 0,023 | 31,0 % | 55,3 | 49 % |

*Fuente: elaboración propia con datos de la Superintendencia de Sociedades. AUC y AUC-PR ponderados por el número de eventos de
cada año. Detalle y gráfica por año en el Anexo C.*

*Tabla 7. Criterios técnicos (condición mínima) y su cumplimiento*

| Criterio | Meta | Árboles | Logística |
|---|---|---|---|
| AUC | 0,80 o más, límite inferior del IC de 0,75 o más | Cumple (0,857; 0,836) | Cumple (0,832; 0,809) |
| AUC-PR | 4 veces la prevalencia (0,026) o más | Cumple (0,068) | Cumple (0,054) |
| Mejora sobre las líneas base | AUC por encima de Altman y Ohlson | Cumple (+0,13) | Cumple (+0,10) |
| Calibración | Brier menor que el de la tasa base; pendiente entre 0,8 y 1,2 | Brier 0,0057 frente a 0,0058, pero pendiente 0,52: **no cumple todavía**; se recalibra con regresión isotónica en la ventana de validación | Cumple (Brier 0,0057 frente a 0,0058; pendiente 1,04) |
| Estabilidad | PSI menor que 0,25 | Cumple (máximo 0,02) | Cumple (máximo 0,02) |

**Punto de operación.** El tamaño de la lista es una decisión de negocio, no del modelo. La Figura 1 muestra el intercambio:
con la lista del 10 % (unas 930 empresas de la cadena al año) el candidato captura el 56,5 % de las insolvencias con 30,4
alertas por evento; con el 7,5 % capturaría el 51,7 % con 24,9. La lógica de la regla de decisión es: *el comité fija la
capacidad; el modelo ordena; la lista se recorta donde las alertas por evento llegan a 32*.

![Figura 1. Insolvencias capturadas frente a alertas revisadas por cada una, según el tamaño de la lista.](figuras/a02_punto_de_operacion.png)

**Años débiles (2020 y 2024).** En 2020 (eventos de 2021) el modelo solo tenía dos años y 125 eventos para entrenar, la tasa
de insolvencia fue la más baja del periodo (0,43 %) por los decretos de emergencia (560 y 772 de 2020) y los alivios de cartera,
y las empresas que cayeron estaban menos endeudadas que en los otros años (apalancamiento mediano de 0,62 frente a 0,70-0,76).
En 2024 (eventos de 2025) la población no cambió (PSI de 0,005), pero sí la relación entre razones y evento: las empresas que
cayeron tenían ROA mediano positivo y más peso de proveedores, señales menos evidentes. La logística bajó al 37,5 % de captura y
los árboles se mantuvieron en el 54,7 %. Esto justifica preferir el candidato no lineal y tener un monitoreo que detecte la
caída (sección 8).

**Qué entrega la construcción (siguiente curso).** El modelo entrenado y su ficha, la lista de vigilancia con los tres
factores por empresa, la evaluación con 2025 como prueba final, la calibración, el código reproducible y el documento de
estructura inicial (sección 9).

# 8. Monitoreo y control

El monitoreo usa las mismas métricas de la ejecución, de modo que lo que se valida en la construcción es lo que se vigila en
la operación (sinergia ejecución-control). Sigue el ciclo DMAIC: **definir** las métricas y sus metas (Tablas 2 y 7),
**medir** cada vez que se publican estados o cortes de insolvencia, **analizar** las desviaciones contra límites de control,
**mejorar** (recalibrar o reentrenar) y **controlar** con la hoja de la Tabla 8.

*Tabla 8. Hoja de control del sistema de alerta*

| Qué se mide | Cada cuánto | Referencia y límite | Quién revisa | Acción si se sale | Cómo se verifica |
|---|---|---|---|---|---|
| Captura de insolvencias en la lista (M2) | Anual, al cerrar el año de eventos; seguimiento mensual con los cortes | Carta p: línea central 54,8 %; alerta bajo 2 sigma (42 % con 64 eventos); acción bajo 3 sigma (36 %) | Analista de modelos; comité de riesgo | Bajo 2 sigma: análisis de causa; bajo 3 sigma o dos años seguidos bajo 2 sigma: reentrenar | Retroprueba del año con el código versionado |
| AUC y AUC-PR | Anual | AUC 0,80; AUC-PR 4 veces la prevalencia | Validación independiente | Revisar variables; recalibrar | Informe de validación |
| Alertas por evento (M3) | Trimestral | 32 o menos | Comité de riesgo | Ajustar el tamaño de la lista | Curva de la Figura 1 actualizada |
| Estabilidad de la población (PSI del puntaje y de cada razón) | Cada publicación de estados (anual) y cada corte de insolvencia | 0,10 alerta; 0,25 acción | Analista de modelos | Sobre 0,25: revisar datos y reentrenar | Reporte de PSI por variable |
| Calibración (eventos esperados frente a observados) | Anual | Pendiente entre 0,8 y 1,2 | Analista de modelos | Recalibrar con Platt | Prueba de Hosmer-Lemeshow o pendiente |
| Calidad de datos (conteos, columnas, NIT sin cruce, fechas de admisión faltantes) | Cada descarga | Conteos esperados del instructivo; cobertura de fecha de admisión 95 % o más | Ingeniero de datos | Detener la actualización y corregir | Pruebas automáticas del cargue |
| Uso de la lista (alertas atendidas, decisiones tomadas) | Mensual | 75 % de las alertas altas atendidas en 30 días | Líder funcional | Capacitación y ajuste del flujo | Bitácora del comité |
| Deuda en riesgo anticipada (M1) | Anual | 10 puntos sobre la regla actual | Patrocinador | Revisar el valor del sistema | Retroprueba de deuda |

**Carta de control de la captura.** Como la captura es una proporción (insolvencias capturadas sobre insolvencias del año), se
controla con una **carta p**. Los límites salen de la historia estable 2021-2023 (54,8 % de captura) y su ancho depende del
número de eventos del año. Aplicada a la retroprueba de la alternativa logística, la carta marca 2024 por debajo del límite de
alerta (37,5 % frente a 42,4 %): es exactamente la señal que habría llevado a revisar el modelo un año antes de que la caída se
viera en pérdidas.

![Figura 2. Carta de control p de la captura en la retroprueba.](figuras/a03_carta_control_captura.png)

**Recalibración y reentrenamiento.** Se distingue entre **recalibrar** (reestimar los parámetros con los años nuevos,
manteniendo variables y enfoque) y **revalidar** el enfoque: si al recalibrar cambia de forma fundamental uno o dos supuestos
clave (por ejemplo, la relación entre apalancamiento e insolvencia, o la definición del evento), el modelo se valida otra vez
frente al problema de negocio antes de volver a usarse. El reentrenamiento ordinario es anual, cuando Supersociedades publica
los estados del año anterior (julio); el extraordinario lo dispara la hoja de control. Cada versión queda en el repositorio con
su informe.

**Control del proyecto.** Además del modelo, se controla el proyecto de construcción con las métricas de desempeño de la carta
del proyecto: hitos semanales cumplidos (7 de 8 o más), horas ejecutadas frente a planeadas (desviación de 10 % o menos),
desembolso en datos ($0) y entregables del núcleo (4 de 4).

# 9. Cierre

El cierre convierte el modelo en algo que el banco usa y mantiene. Tiene cinco componentes.

**1. Aceptación formal del producto.** Se firma un acta de aceptación cuando el modelo pasa la prueba de aceptación, que es la
lista de criterios de las Tablas 2 y 7 medida con la prueba final (2025) y con el modo sombra. La lista de cuestiones a
corregir que entregue el patrocinador se cierra antes del acta; el monitoreo de la sección 8 durante la construcción busca que
esa lista sea corta. Se verifica también que **los resultados siguen respondiendo la pregunta original**: priorizar con
capacidad fija para reducir la pérdida.

*Tabla 9. Coherencia de los resultados con los requerimientos (prueba de aceptación)*

| Requerimiento | Criterio de aceptación | Evidencia hoy |
|---|---|---|
| U1. Deuda en riesgo anticipada | M1 10 puntos o más sobre la regla actual | 83 % frente a 67 % (mediana) |
| U2. Eventos con alerta previa | M2 45 % o más | 56,5 % |
| R1. Exceso de alertas | M3 32 o menos | 30,4 |
| B1. Explicación | 100 % de las alertas con tres factores; utilidad 4 de 5 o más según expertos | Se prueba en la construcción |
| B3. Validación y reproducibilidad | Mismos resultados con el mismo corte; prueba fuera de tiempo | Código versionado; origen móvil |
| R3. Estabilidad | PSI menor que 0,25 | Máximo 0,02 |

**2. Documento final y de estructura inicial.** Se escribe mientras se construye, para que el modelo sea repetible y por lo
tanto confiable: supuestos clave del negocio y del problema; fuentes y esquema de datos; preprocesamiento; enfoque del modelo y
elementos de revisión; código documentado (el repositorio ya lo tiene); recomendaciones de mejora. Con él, una persona nueva
reconstruye el modelo y obtiene los mismos resultados. Incluye el manual de usuario (cómo leer la ficha de cada alerta) y el
manual de actualización (cómo descargar, reentrenar y validar).

**3. Entrenamiento e implementación.** La implementación tiene tres pasos: integración (3 meses), **modo sombra** (6 meses: la
lista se genera pero no cambia decisiones, y se compara con lo que hizo el proceso actual) y **piloto campeón-retador** (3
meses: la mitad de las oficinas usa la lista y la otra mitad no; se comparan días de anticipación frente a la mora, migración
de calificación y pérdida realizada). El entrenamiento es para tres públicos: el comité (qué significa cada nivel de alerta y
qué decisión dispara), los analistas de seguimiento (cómo leer los tres factores y **no sacar conclusiones que el modelo no
soporta**: un puntaje alto no es un incumplimiento) y el equipo técnico (manual de actualización). Su costo está en el
presupuesto.

**4. Estudio financiero.** Como los objetivos los define el banco y los resultados se miden en pérdida evitada y costos, se
hace un **estudio financiero** (no económico) a cinco años, con una tasa de descuento de 13 % anual. El beneficio es
**incremental frente al proceso actual**: la deuda de las empresas que entran en insolvencia y que el candidato anticipa por
encima de la regla de apalancamiento (0,32 billones de pesos al año en la cadena, promedio 2021-2024), multiplicada
por la participación del banco (12 %), la pérdida dado el incumplimiento (45 %), la fracción mitigable al actuar un año antes
(20 %) y la adopción (75 %). Los costos incluyen la inversión inicial (380 millones), la operación (150 millones al año), las
horas de revisión de alertas y el margen que se pierde con las falsas alarmas. Supuestos y escenarios en el Anexo D.

*Tabla 10. Resultado del estudio financiero (millones de pesos)*

| Indicador | Escenario base |
|---|---|
| Beneficio anual (pérdida evitada) | 2.581 |
| Costos anuales (operación, revisión y falsas alarmas) | 597 |
| Flujo neto anual | 1.984 |
| VPN a 5 años (13 %) | 4.711 |
| TIR | 167 % |
| Relación beneficio/costo | 3,3 |
| Recuperación de la inversión | 15 meses desde la inversión |

La conclusión no depende de un supuesto optimista: el VPN es positivo desde una adopción del 14 % y en todos los
escenarios de pérdida dado el incumplimiento (30 % a 60 %) y de participación del banco (6 % a 20 %) (Figura 3). Lo que sí
mueve el resultado es la **adopción**, por eso el cierre insiste en el entrenamiento y en medir el uso de la lista. El año
2020 se deja fuera de la base porque una sola obra civil concentra el 92 % de la deuda de ese año; con el candidato,
incluirlo casi no cambia el resultado (VPN de 4.542 millones), porque ese caso no quedó en su lista.

![Figura 3. Sensibilidad del VPN a la adopción y a la fracción de pérdida mitigable.](figuras/a04_sensibilidad_vpn.png)

**5. Satisfacción y lecciones aprendidas.** Al final del piloto se mide la satisfacción de los interesados con la encuesta de
Kano aplicada al inicio (los requerimientos básicos deben quedar cumplidos y los unidimensionales, mejor que la línea base) y
con la calificación de utilidad de las explicaciones (4 de 5 o más). Se registran las lecciones aprendidas y se comunican los
beneficios medidos (pérdida evitada frente al grupo de control), porque mostrar el valor logrado es lo que consigue apoyo para
los siguientes proyectos de analytics del banco. El cierre contractual y financiero termina con el balance del presupuesto y
la entrega formal del repositorio, los manuales y el plan de mantenimiento.

# 10. Beneficios esperados revisados

> **Por completar: Pablo (1 página).** Revisar los beneficios que se plantearon al inicio con lo que hoy se sabe:
>
> - **Cuantitativos:** pérdida evitada, VPN y relación beneficio/costo de la Tabla 10 (sección 9) y el Anexo D. Comparar con lo
>   que se esperaba antes (77 % de deuda anticipada con 60 eventos; no se sostuvo) y explicar por qué la cifra nueva es más
>   confiable (origen móvil completo, sin fuga, incremental frente al proceso actual, sin el caso atípico de 2020).
> - **Operativos:** 30 alertas por insolvencia capturada en lugar de 55 (casi la mitad de revisiones inútiles); 56,5 % de las
>   insolvencias con un año de aviso en lugar de 31 %.
> - **Cualitativos:** seguimiento preventivo en lugar de reactivo; cumplimiento de lo que esperan el SARC y la NIIF 9 (aumento
>   significativo del riesgo); decisiones documentadas y explicables; capacidad replicable para otros sectores.
> - **Beneficios que ya no se esperan** y por qué: valor de referencia de inmuebles e índice territorial (sin datos
>   suficientes), contexto del mercado de vivienda (no aportó en la prueba).
> - Una línea sobre quién gana y quién asume costos (constructoras sanas: mejores condiciones; empresas con alerta: más
>   exigencias).

# 11. Cronograma ajustado

El cronograma de la carta del proyecto se ajusta en tres sentidos: (i) la etapa académica ya terminó y se compara lo planeado
con lo real; (ii) la **construcción del modelo no se programa dentro de este curso**, sino en el siguiente (8 semanas), y (iii) la
implementación en el banco se planea como una etapa aparte, sujeta a la aprobación del patrocinador. Las fechas de la
construcción suponen que el siguiente curso empieza el 18 de enero de 2027; si cambia, el plan se desplaza completo.

El avance real de la etapa académica frente a lo planeado está en el Anexo F: todas las entregas se hicieron en su fecha; el
alcance se ajustó dos veces por control de cambios (sección 5) y las correcciones de la etiqueta y de la unión de cortes
consumieron la holgura prevista.

*Tabla 11. Construcción del modelo (siguiente curso, supuesto: 18 de enero a 14 de marzo de 2027; 320 h)*

| Semana (fechas) | Actividades | Entregable | Hito de revisión | Responsable |
|---|---|---|---|---|
| 1 (18-24 ene) | Descarga de los estados 2025 y de los cortes nuevos; pruebas automáticas de datos | Panel 2018-2025 | Conteos frente al instructivo | Miguel Ángel |
| 2 (25-31 ene) | Etiqueta 2026, variable de ausencia de reporte, diccionario de datos | Panel con etiqueta | Cero estados posteriores a la admisión | Miguel Ángel y Camilo |
| 3 (1-7 feb) | Líneas base (Altman, Ohlson, regla) y logística con origen móvil | Tabla de referencias | Revisión del tutor | Camilo |
| 4 (8-14 feb) | Árboles potenciados, ajuste de hiperparámetros en la ventana de validación | Modelo candidato | Criterios técnicos (Tabla 7) | Camilo |
| 5 (15-21 feb) | Calibración, prueba final con 2025, punto de operación | Informe de evaluación | Selección del modelo con la regla de negocio | Camilo y Pablo |
| 6 (22-28 feb) | Explicaciones SHAP, ficha por empresa, prueba de utilidad con 3 a 5 expertos | Ficha de alertas | Utilidad 4 de 5 o más | Pablo y Diana |
| 7 (1-7 mar) | Documento de estructura inicial, manuales, hoja de control, kit de réplica con datos internos | Documentación | Otro integrante reproduce el modelo sin ayuda | Diana y Miguel Ángel |
| 8 (8-14 mar) | Holgura (16 h), presentación al patrocinador y entrega | Entrega final | Aceptación del patrocinador | Equipo |

*Tabla 12. Implementación en el banco (sujeta a aprobación; abril de 2027 a marzo de 2028)*

| Fase | Fechas | Entregable | Criterio para pasar a la siguiente |
|---|---|---|---|
| Integración y validación independiente | abr-jun 2027 | Modelo en el sistema de seguimiento; informe de validación (SR 11-7, SARC) | Validación aprobada |
| Entrenamiento | jun 2027 | Comité, analistas y equipo técnico capacitados | 100 % de los usuarios capacitados |
| Modo sombra | jul-dic 2027 | Comparación con el proceso actual | Criterios de la Tabla 9 con datos internos |
| Piloto campeón-retador | ene-mar 2028 | Resultado contra grupo de control | Pérdida o anticipación mejor que el grupo de control |
| Cierre y paso a operación | mar 2028 | Acta de aceptación, manuales, plan de mantenimiento | Firma del patrocinador |

Restricciones que respeta el plan: tiempo (8 semanas con 16 h de holgura), presupuesto ($0 de desembolso en la construcción)
y alcance (cadena de valor inmobiliaria; todas las industrias solo si se aprueba el cambio CC-02).

# 12. Conclusiones

> **Por completar: Diana Marcela (media página).** Tres o cuatro ideas: (1) el problema de negocio y su tamaño; (2) qué
> demuestran los datos públicos (el candidato captura el 56,5 % de las insolvencias con un año de anticipación, frente al 31 %
> del proceso actual, sin fuga); (3) por qué vale la pena (VPN y adopción mínima, sección 9) y qué lo pone en riesgo (adopción,
> cambio de régimen, datos internos ausentes); (4) qué sigue (construcción en el siguiente curso y piloto en el banco).
> Mantener presente el concepto de negocio, como pidió la profesora.

# Referencias

Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of
Finance, 23*(4), 589-609.

Altman, E. I. (1995). Predicting financial distress of companies: Revisiting the Z-score and ZETA models. En *Handbook of
research methods and applications in empirical finance* (2013 ed.). Edward Elgar.

Banco Central Europeo. (2017). *Guidance to banks on non-performing loans*. ECB Banking Supervision.

Barboza, F., Kimura, H., & Altman, E. (2017). Machine learning models and bankruptcy prediction. *Expert Systems with
Applications, 83*, 405-417.

Blöchlinger, A., & Leippold, M. (2006). Economic benefit of powerful credit scoring. *Journal of Banking & Finance, 30*(3),
851-873.

Caicedo Carrero, A., & Roque, D. I. (2025). Application of the Zavgren model for assessing financial insolvency in the
construction industry (2018-2022). *Revista CEA, 11*(26).

Cascarino, G., Moscatelli, M., & Parlapiano, F. (2022). *Explainable artificial intelligence: Interpreting default forecasting
models based on machine learning* (Questioni di Economia e Finanza 674). Banca d'Italia.

European Banking Authority. (2020). *Guidelines on loan origination and monitoring* (EBA/GL/2020/06).

INFORMS. (2014). *Certified Analytics Professional (CAP) examination study guide*. INFORMS.

Jones, S., Johnstone, D., & Wilson, R. (2017). Predicting corporate bankruptcy: An evaluation of alternative statistical
frameworks. *Journal of Business Finance & Accounting, 44*(1-2), 3-34.

Kristanti, F. T., Safriza, Z., & Salim, D. F. (2023). Are Indonesian construction companies financially distressed? A
prediction using artificial neural networks. *Investment Management and Financial Innovations, 20*(2), 41-52.

Lessmann, S., Baesens, B., Seow, H.-V., & Thomas, L. C. (2015). Benchmarking state-of-the-art classification algorithms for
credit scoring: An update of research. *European Journal of Operational Research, 247*(1), 124-136.

Machado, M., Chen, D., & Osterrieder, J. (2025). Forecasting commercial customers' credit risk through early warning signals
data. *Decision Analytics Journal*.

Moscatelli, M., Narizzano, S., Parlapiano, F., & Viggiano, G. (2019). *Corporate default forecasting with machine learning*
(Temi di discussione 1256). Banca d'Italia.

Ohlson, J. A. (1980). Financial ratios and the probabilistic prediction of bankruptcy. *Journal of Accounting Research,
18*(1), 109-131.

Roberts, D. R., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic
structure. *Ecography, 40*(8), 913-929.

Shumway, T. (2001). Forecasting bankruptcy more accurately: A simple hazard model. *The Journal of Business, 74*(1), 101-124.

Stein, R. M. (2005). The relationship between default prediction and lending profits: Integrating ROC analysis and loan
pricing. *Journal of Banking & Finance, 29*(5), 1213-1236.

Superintendencia de Sociedades. (2026a). *Estados financieros NIIF y carátula* [Conjuntos de datos]. Datos Abiertos Colombia.

Superintendencia de Sociedades. (2026b). *Base de procesos de insolvencia, cortes de diciembre de 2019 a octubre de 2026*
[Conjuntos de datos].

Superintendencia Financiera de Colombia. (2026). *Saldo de las captaciones y colocaciones por municipios* [Conjunto de datos,
u2wk-tfe3]. Datos Abiertos Colombia.

Verbraken, T., Bravo, C., Weber, R., & Baesens, B. (2014). Development and application of consumer credit scoring models using
profit-based classification measures. *European Journal of Operational Research, 238*(2), 505-513.

> **Por completar: cada dueño de sección** agrega las referencias que cite (Banco de la República, Camacol, DANE, Hillson y
> las del informe de datos).

# Anexo A. Carta del proyecto ajustada

> **Por completar: Diana Marcela.** La carta del proyecto en el formato del curso, ajustada: título y alcance de la cadena de
> valor inmobiliaria; problema y pregunta de negocio de la sección 1; métricas de la Tabla 2 con línea base y meta (ninguna
> "por levantar"); umbral de alerta (lista del 10 %); beneficios de la sección 10; equipo y roles; cronograma con las Tablas
> 11 y 12 y el Anexo F (fechas calendario, entregables, hitos y holgura); restricciones. Partir de `entregas/guia1/Guia1_Carta_del_proyecto.pdf`.

# Anexo B. Tablas de calidad y de limpieza

> **Por completar: Miguel Ángel.** Tabla de indicadores de calidad por fuente y dimensión (con claridad y formato separados) y
> tabla de limpieza paso a paso (filas, empresas y eventos en cada paso). Están en Drive: `procesados/guia4/` (tablas de Diana).

# Anexo C. Resultados de la retroprueba por año

![Figura C1. Desempeño por año de prueba de los modelos preseleccionados y de las líneas base.](figuras/a01_modelos_por_anio.png)

*Tabla C1. Resultados por año (origen móvil, sin fuga). M1: deuda financiera de las empresas con evento que estaba en la lista.*

| Año de prueba | Eventos (entrenamiento) | Modelo | AUC | AUC-PR | Captura 10 % | Alertas por evento | M1 |
|---|---|---|---|---|---|---|---|
| 2020 | 41 (125) | Logística | 0,780 | 0,028 | 43,9 % | 53,2 | 95 % |
| 2020 | 41 (125) | Árboles | 0,817 | 0,029 | 51,2 % | 45,6 | 3 % |
| 2020 | 41 (125) | Regla | 0,688 | 0,013 | 24,4 % | 95,7 | 1 % |
| 2021 | 44 (166) | Logística | 0,827 | 0,065 | 52,3 % | 40,4 | 88 % |
| 2021 | 44 (166) | Árboles | 0,840 | 0,069 | 50,0 % | 42,3 | 75 % |
| 2021 | 44 (166) | Regla | 0,769 | 0,027 | 43,2 % | 48,9 | 67 % |
| 2022 | 58 (210) | Logística | 0,851 | 0,060 | 53,4 % | 30,7 | 94 % |
| 2022 | 58 (210) | Árboles | 0,891 | 0,092 | 63,8 % | 25,8 | 96 % |
| 2022 | 58 (210) | Regla | 0,775 | 0,036 | 34,5 % | 47,6 | 71 % |
| 2023 | 64 (268) | Logística | 0,870 | 0,072 | 57,8 % | 25,6 | 87 % |
| 2023 | 64 (268) | Árboles | 0,872 | 0,088 | 59,4 % | 25,0 | 83 % |
| 2023 | 64 (268) | Regla | 0,776 | 0,036 | 29,7 % | 49,9 | 36 % |
| 2024 | 64 (332) | Logística | 0,815 | 0,038 | 37,5 % | 35,8 | 89 % |
| 2024 | 64 (332) | Árboles | 0,847 | 0,051 | 54,7 % | 24,6 | 94 % |
| 2024 | 64 (332) | Regla | 0,772 | 0,027 | 25,0 % | 53,8 | 69 % |

En 2020 una sola obra civil concentra el 92 % de la deuda de las empresas con evento: la logística la anticipó y los árboles no, por eso M1 se resume con la mediana anual y no con el promedio. En la construcción se evaluará una combinación simple de los dos modelos (promedio de rangos) para no depender de un solo caso.

*Tabla C2. Diagnóstico de los años de prueba*

| Año de prueba | Tasa de evento | Apalancamiento mediano de los eventos | ROA mediano de los eventos | Eventos de proveedores | PSI del puntaje |
|---|---|---|---|---|---|
| 2020.0 | 0,43 % | 0,62 | -1,1 % | 24 % | 0,020 |
| 2021.0 | 0,47 % | 0,73 | -0,5 % | 18 % | 0,017 |
| 2022.0 | 0,61 % | 0,76 | -0,5 % | 21 % | 0,013 |
| 2023.0 | 0,68 % | 0,75 | -3,2 % | 19 % | 0,006 |
| 2024.0 | 0,74 % | 0,70 | 0,2 % | 23 % | 0,005 |

*Calibración (Platt, ajustada en el entrenamiento):* logística, Brier 0,0057 frente a 0,0058 de la tasa base, pendiente 1,04 y 293 eventos esperados frente a 271 observados; árboles, Brier 0,0057, pendiente 0,52 y 286 esperados.

# Anexo D. Supuestos y escenarios del estudio financiero

*Tabla D1. Supuestos*

| Supuesto | Valor | Fuente o razón |
|---|---|---|
| Participación del banco en la cartera de la cadena | 12 % | Banco grande de referencia; sensibilidad de 6 % a 20 % |
| Pérdida dado el incumplimiento | 45 % | Rango de 30 % a 60 %; recuperación de 68,7 centavos por dólar en Colombia (Banco Mundial, *Doing Business 2020*) implica cerca de 31 % |
| Fracción de la pérdida mitigable al actuar un año antes | 20 % | Rango de 10 % a 30 %; McKinsey (2012) reporta reducciones de provisiones de 10 % a 20 % con mejor monitoreo |
| Adopción (alertas sobre las que el comité actúa) | 75 % | Sensibilidad de 25 % a 100 % (Figura 3) |
| Revisión de cada alerta | 6 h a $60.000 | Tarifa usada en todo el proyecto |
| Costo de una falsa alarma | $5 millones | Margen perdido por cupos reducidos o garantías pedidas sin necesidad |
| Inversión inicial | $380 millones | Integración y tablero 120; validación independiente 60; ajuste con datos internos 80; modo sombra 45; manuales y capacitación 35; gestión 40 |
| Operación anual | $150 millones | Analista de modelos (media jornada) 60; recalibración y validación anual 50; datos y cómputo 20; capacitación continua 20 |
| Tasa de descuento y horizonte | 13 % anual; 5 años | Año 1 sin beneficio (integración, modo sombra y piloto) |
| Deuda incremental anticipada (toda la cadena) | 0,32 billones al año | Retroprueba 2021-2024: candidato menos regla de apalancamiento |

*Tabla D2. Escenarios (millones de pesos)*

| Escenario | Beneficio anual | Flujo neto anual | VPN | TIR | B/C | Recuperación |
|---|---|---|---|---|---|---|
| Base | 2.581 | 1.984 | 4.711 | 167 % | 3,3 | 15 meses |
| PDI 30 % | 1.721 | 1.124 | 2.446 | 112 % | 2,2 | 18 meses |
| PDI 60 % | 3.441 | 2.845 | 6.976 | 211 % | 4,3 | 14 meses |
| Participación 6 % | 1.290 | 917 | 1.902 | 96 % | 2,3 | 19 meses |
| Participación 20 % | 4.302 | 3.407 | 8.456 | 237 % | 3,9 | 14 meses |
| Costo operación +50 % | 2.581 | 1.909 | 4.447 | 156 % | 2,9 | 16 meses |
| Inversión +50 % | 2.581 | 1.984 | 4.521 | 131 % | 3,0 | 16 meses |
| Incluye 2020 (caso atípico) | 2.517 | 1.920 | 4.542 | 163 % | 3,2 | 15 meses |
| Con la logística (alternativa) | 2.553 | 1.957 | 4.638 | 166 % | 3,2 | 15 meses |

Con una adopción del 25 % y una fracción mitigable del 10 % el VPN es negativo (−238 millones): es el único escenario de la Figura 3 en que el proyecto no se paga.

# Anexo E. Reproducibilidad

Todo lo cuantitativo de las secciones 7 a 9 sale de `datos/scripts/anteproyecto_evaluacion.py` en el repositorio del equipo
(github.com/camilo7100/grupo26-alerta-temprana-insolvencia). Desde la carpeta `datos/`, con los datos descargados según
`datos/LEEME_DATOS.md`, se corre `python -I scripts/anteproyecto_evaluacion.py` (unos 2 minutos); escribe las tablas en
`docs/anteproyecto/tablas/` y las figuras en `docs/anteproyecto/figuras/`. Semilla fija (26) para el remuestreo.

# Anexo F. Avance de la etapa académica

*Tabla F1. Etapa académica: planeado frente a real (5 de octubre a 25 de noviembre de 2026)*

| Fase | Entregable | Fecha | Estado |
|---|---|---|---|
| Inicio y problema de negocio | Carta del proyecto | 18 oct | Entregado (90 %) |
| Problema de analytics | Planteamiento, Kano, fuentes y estado del arte | 25 oct | Entregado (94 %) |
| Riesgos | RBS y AMEF | 1 nov | Entregado (95 %) |
| Avance | Video de avance | 1 nov | Entregado (91 %) |
| Datos | Calidad, limpieza y entendimiento | 15 nov | Entregado (100 %) |
| Enfoque, monitoreo y cierre | Anteproyecto | 25 nov | Este documento |
| Presentación | Video final | 26 nov | En preparación |
