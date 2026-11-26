---
title: "Anteproyecto. Sistema de alerta temprana de insolvencia en la cadena de valor inmobiliaria"
subtitle: "Universidad de los Andes · Maestría en Inteligencia Analítica de Datos (MIAD) · Gerencia de Proyectos de Analytics"
author: "Grupo 26: Diana Marcela, Miguel Ángel, Pablo y Camilo Ruiz  -  25 de noviembre de 2026"
date: "Repositorio: https://github.com/camilo7100/grupo26-alerta-temprana-insolvencia"
lang: es
---

> **POR COMPLETAR. Resumen (máximo 200 palabras).** Problema: la pérdida por insolvencias detectadas tarde en la cartera de la
> cadena de valor inmobiliaria. Solución: lista de vigilancia anual con datos públicos. Resultados de la retroprueba (sección 7):
> el candidato captura el 56,5 % de las insolvencias con 30,4 alertas por insolvencia, frente al 31 % del proceso actual.
> Valor (sección 9): VPN de 4.711 millones a cinco años, positivo desde 14 % de adopción. Plan: construcción en ocho semanas e
> implementación con modo sombra y piloto (sección 11). Sin nombrar las guías del curso.

**Índice de figuras**

- Figura 1. Razones financieras del año t según si la empresa es admitida a insolvencia en t+1
- Figura 2. RBS del proyecto, niveles 0 a 2, con el número de riesgos de nivel 3 y el RPN máximo de cada rama
- Figura 3. Insolvencias capturadas frente a alertas revisadas por cada una, según el tamaño de la lista
- Figura 4. Carta de control p de la captura en la retroprueba
- Figura 5. Sensibilidad del VPN a la adopción y a la fracción de pérdida mitigable
- Figura B1. Tasa de insolvencia por subsector y por quintil de tamaño
- Figura C1. Desempeño por año de prueba de los modelos preseleccionados y de las líneas base

# 1. Introducción y problema de negocio

**Contexto.** Los bancos colombianos financian a toda la cadena de valor inmobiliaria: constructoras e inmobiliarias y los
proveedores de la obra (canteras, cemento y concreto, acero, comercio de materiales, ingeniería y alquiler de maquinaria). La
cartera comercial del sistema financiero suma 414 billones de pesos y 21,4 billones (5,2 %) están en las categorías de riesgo C
a E (Superintendencia Financiera de Colombia, 2026). El momento del sector es crítico: la mora de la construcción residencial
supera su promedio de cinco años, con más deterioro en empresas medianas y pequeñas (Banco de la República, 2025); las ventas de
vivienda nueva de los doce meses a mayo de 2026 fueron 33,6 % menores que en 2022 (Forbes Colombia, 2026) y el área licenciada
para vivienda cayó 10,9 % en agosto de 2026 (DANE, 2026). Cada año entre 41 y 76 empresas de la cadena que reportan a la
Superintendencia de Sociedades son admitidas a un proceso de insolvencia (sección 4). Todas estas cifras son públicas; el banco
es un escenario de referencia y lo que se supone de él (participación en la cartera, costos, pérdida dado el incumplimiento) se
declara como supuesto (Anexo D).

**Necesidad de la compañía.** Hoy el banco detecta el deterioro de una empresa cuando ya hay mora o una solicitud de
insolvencia: el seguimiento se apoya en estados financieros anuales que se revisan uno a uno y no hay una medida comparable del
riesgo entre empresas. La regulación pide lo contrario: el SARC exige basar el seguimiento en la información financiera del
deudor (Superintendencia Financiera de Colombia, 2008) y los supervisores esperan indicadores de alerta temprana y listas de
vigilancia (European Banking Authority, 2020). En términos de la carta del proyecto:

- **Qué se requiere hacer:** una lista de vigilancia anual que ordene a las empresas de la cadena por su probabilidad de ser
  admitidas a insolvencia en los doce meses siguientes, con la explicación de cada alerta.
- **Para quién:** para la vicepresidencia de riesgo, que patrocina el proyecto, y para el comité de crédito y los analistas de
  seguimiento, que usan la lista.
- **Quién participa y por qué dedicarle recursos:** Tabla 1. La razón de fondo es económica: cada empresa que entra en
  insolvencia sin aviso se traduce en pérdida y provisión, y un mejor monitoreo reduce las provisiones entre 10 % y 20 %
  (McKinsey & Company, 2012). El estudio financiero de la sección 9 estima el valor para el banco de referencia.

**Pregunta de negocio.** ¿Cómo priorizar la revisión de la cartera comercial de la cadena de valor inmobiliaria para actuar al
menos un año antes de que una empresa entre en insolvencia y así reducir la pérdida esperada, con una capacidad de revisión
limitada?

*Tabla 1. Interesados, participación y cómo los afecta el proyecto*

| Interesado | Papel | Participación | Efecto del proyecto |
|-----------------|--------------|----------------|-------------------------|
| Vicepresidencia de riesgo | Patrocinador | Aprueba alcance, metas y uso de la lista | Positivo: menos pérdida y provisiones |
| Comité de crédito y analistas de seguimiento | Usuarios | Revisan la lista y deciden la acción | Positivo: priorizan con criterio explícito. Negativo: carga de revisión (unas 30 alertas por insolvencia capturada) |
| Banca empresarial y de constructor | Usuarios | Ejecutan las acciones con el cliente | Positivo: actúan antes. Negativo: fricción comercial con clientes alertados |
| Validación de modelos y auditoría | Control | Validan y auditan el modelo | Positivo: modelo documentado y reproducible |
| Tecnología y gobierno de datos | Soporte | Integran y actualizan las fuentes | Negativo: carga de integración |
| Empresas sanas de la cadena | Afectados | No participan | Positivo: condiciones de crédito acordes con su riesgo |
| Empresas con alerta | Afectados | No participan | Negativo: más exigencias (información, garantías, cupos) |
| Compradores de vivienda | Afectados indirectos | No participan | Positivo: menos obras detenidas por insolvencias no anticipadas |
| Equipo del proyecto (4 integrantes) | Ejecución | Diseña, construye, valida y documenta | — |
| Supersociedades y Superfinanciera | Fuentes de datos | Publican los datos abiertos | — |

*Fuente: elaboración propia.*

**Factores críticos y beneficios esperados.** Los factores críticos de satisfacción son alertas con pocos falsos positivos,
anticipación suficiente para actuar, explicación de cada alerta y estabilidad entre años. Los beneficios esperados son
cuantitativos (menos pérdida y provisión, más insolvencias con aviso previo, menos revisiones inútiles) y cualitativos
(seguimiento preventivo en lugar de reactivo, decisiones documentadas ante el supervisor y una capacidad replicable a otros
sectores); la sección 10 los revisa con las cifras de la retroprueba.

**Criterios de éxito y métricas de desempeño.** Las métricas se derivan de la descomposición de la pérdida esperada
(probabilidad de incumplimiento × pérdida dado el incumplimiento × exposición): el proyecto actúa sobre la identificación
anticipada de la probabilidad y mide su efecto en la deuda que alcanza a anticipar. Se organizan en tres niveles (Tabla 2): la
métrica de negocio, que solo se puede medir con datos internos del banco; las submétricas de negocio, que ya tienen línea base y
meta con datos públicos (Tabla 4, sección 2), y las métricas de desempeño del proyecto, que controlan la triple restricción de
tiempo, costo y alcance (James, 2018). Todas alimentan la hoja de control de la sección 8.

*Tabla 2. Criterios de éxito y métricas de desempeño del proyecto*

| Dimensión | Métrica | Línea base | Meta (criterio de éxito) | Cómo se sigue |
|------------------|--------------------------------|-------------|----------------|-----------------|
| Negocio | Pérdida esperada de la cartera de la cadena | Se mide con datos internos en el modo sombra | Menor que la del grupo de control en el piloto | Piloto campeón-retador (sección 9) |
| Negocio | Submétricas M1 a M6: deuda en riesgo anticipada, insolvencias con alerta, alertas por insolvencia, anticipación, oportunidad, cobertura y explicación | Medidas en la retroprueba (Tabla 4) | Tabla 4 | Hoja de control anual (sección 8) |
| Entrega del modelo | Criterios técnicos: AUC, AUC-PR, calibración y estabilidad | Línea base de Altman, Ohlson y la regla actual | Tabla 14 (sección 7) | Informe de validación |
| Proyecto: tiempo | Hitos semanales cumplidos en la construcción | — | 7 de 8 o más en la semana prevista | Reunión semanal |
| Proyecto: esfuerzo | Horas ejecutadas frente a planeadas | 320 h planeadas | Desviación de 10 % o menos | Registro semanal de horas |
| Proyecto: costo | Desembolso en datos, software y licencias | $0 | $0 | Revisión al cierre |
| Proyecto: alcance | Entregables del núcleo: lista, ficha de alertas, evaluación retrospectiva y protocolo de mantenimiento | 0 de 4 | 4 de 4 en la semana 8 | Hitos de la Tabla 18 |
| Proyecto: calidad de datos | Fuentes integradas, validadas y documentadas | 3 fuentes integradas hoy | 100 % con pruebas automáticas al cierre de la semana 2 | Pruebas del cargue |
| Proyecto: reproducibilidad | Otro integrante obtiene los mismos resultados con el instructivo | Verificado (17 minutos) | Mismo resultado en cada versión | Revisión cruzada en el repositorio |

*Fuente: elaboración propia.*

**Alcance y restricciones.** El proyecto incluye la lista de vigilancia para las empresas de la cadena de valor inmobiliaria que
reportan a la Superintendencia de Sociedades, construida con datos públicos 2018-2025, su evaluación retrospectiva, la ficha
explicativa y el plan de monitoreo, mantenimiento y cierre. No incluye la integración con los sistemas del banco ni el uso de sus
datos internos, que pertenecen a la implementación (sección 11). El alcance llegó aquí por dos cambios controlados, descritos en
la sección 5: de una plataforma de riesgo con cuatro componentes a la alerta temprana, y de constructoras e inmobiliarias a la
cadena completa. Las restricciones son: sin presupuesto de desembolso, ocho semanas de construcción con 10 horas semanales por
integrante, sin datos internos del banco y con cómputo personal.

**Cómo está organizado el documento.** La sección 2 traduce el problema de negocio en un problema de analytics, con sus
requerimientos, fuentes y recursos; la 3 presenta el estado del arte; la 4, la calidad, la preparación y el entendimiento de los
datos; la 5, los riesgos y el control de cambios; las secciones 6 a 9 cubren el enfoque, la ejecución, el monitoreo y control y
el cierre; la 10 revisa los beneficios y la 11 ajusta el cronograma. La carta del proyecto ajustada está en el Anexo A.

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

**Requerimientos priorizados.** Los requerimientos se clasificaron con el modelo de Kano (Kano et al., 1984) y se priorizaron por viabilidad e
impacto. La Tabla 3 resume qué se busca potenciar, disminuir, mantener o ignorar.

*Tabla 3. Requerimientos del usuario y tratamiento*

| Tratamiento | Requerimientos | Cómo se mide |
|-------------|--------------------------------------------|-------------------|
| Potenciar | Deuda en riesgo anticipada (U1); insolvencias con alerta previa (U2); explicación de cada alerta (B1) | M1, M2 y porcentaje de alertas con sus tres factores |
| Disminuir | Exceso de alertas (R1); opacidad del puntaje (R2); inestabilidad (R3) | M3 (alertas por evento), PSI |
| Mantener | Cobertura de quienes reportan (B2); validación fuera de tiempo y reproducibilidad (B3); solo datos públicos con licencia (B4) | Cobertura, retroprueba de origen móvil, instructivo reproducible |
| Ignorar en esta fase | Recálculo mensual, lenguaje o nube, diseño gráfico (indiferentes); contexto del mercado de vivienda (no aportó en la prueba) | — |

**Cómo los resultados responden la pregunta de negocio.** La cadena que une el modelo con la pérdida es explícita y cada
eslabón tiene su indicador (Tabla 4):

1. El modelo **ordena** a las empresas por probabilidad de insolvencia a doce meses.
2. El comité revisa el **10 % más riesgoso** (unas 930 empresas de la cadena al año; para un banco con el 12 % de la cartera,
   unas 110 de sus clientes): esa es la capacidad de revisión y el umbral de alerta.
3. Cada nivel de alerta (alto: el 5 % superior de la lista; medio: el siguiente 5 %; bajo: el resto) dispara una
   **decisión concreta**: en el nivel alto, revisión extraordinaria, estados intermedios,
   congelar cupos no usados, pedir garantías o covenants y evaluar el aumento significativo del riesgo (NIIF 9; IASB, 2014); en el medio,
   seguimiento reforzado; en el bajo, el proceso normal.
4. Actuar un año antes reduce la **exposición** y la **pérdida dado el incumplimiento** de las empresas que efectivamente caen.
   La pérdida evitada se estima como *deuda en riesgo anticipada × participación del banco × pérdida dado el incumplimiento ×
   fracción mitigable × adopción* (sección 9).
5. La mejora se demuestra **frente al proceso actual** (aproximado por la regla de apalancamiento que usa el seguimiento
   tradicional) y, en la implementación, con un **modo sombra** y un **piloto con grupo de control**.

*Tabla 4. Métricas de negocio, líneas base medidas y metas (retroprueba 2020-2024 de la cadena, sin fuga)*

| Métrica | Línea base: proceso actual (regla de apalancamiento) | Meta | Resultado del candidato |
|-------------------|-----------------|-------------------|----------------|
| M1. Deuda en riesgo anticipada (mediana anual) | 67 % | Línea base + 10 puntos y por encima del Z″ de Altman + 20 | 83 % |
| M2. Insolvencias con alerta previa (lista del 10 %) | 31 % | 45 % o más | 56,5 % |
| M3. Alertas revisadas por insolvencia capturada | 55 | 32 o menos | 30,4 |
| M4. Anticipación | Se detecta con la mora | 12 meses desde la radicación | 12 meses (por diseño) |
| M5. Oportunidad de actualización | No existe | 30 días después de la publicación de los estados | Se mide en la implementación |
| M6. Cobertura y explicación | No existe | 95 % de quienes reportan; 100 % de alertas con sus tres factores | Se mide en la construcción |

**Recursos (detalle).** El proyecto tiene dos etapas con recursos distintos (Tabla 5). La etapa de construcción no requiere
desembolsos porque usa datos públicos, software libre y equipos propios; la implementación en el banco sí, y su costo entra en
el estudio financiero de la sección 9.

*Tabla 5. Recursos por etapa*

| Recurso | Construcción (siguiente curso, 8 semanas) | Implementación en el banco (12 meses) |
|--------------|---------------------------------------------|---------------------------------------|
| Personas | 4 integrantes, 10 h por semana cada uno (320 h): gerencia y negocio; datos; modelación y validación; beneficios y documentación. Tutor y un experto en riesgo (4 h) | Líder funcional de riesgo, analista de modelos (0,5 de tiempo completo), ingeniero de datos, validación independiente, tecnología |
| Datos | NIIF y carátula de Supersociedades (datos.gov.co), 44 cortes de la base de insolvencia, CIIU de la carátula | Los mismos, más datos internos: exposición, mora, uso de cupos, garantías |
| Tecnología | Python (pandas, scikit-learn, SHAP), Git y GitHub, parquet (menos de 5 GB), Colab o equipos propios | Integración con el sistema de seguimiento de cartera y tablero para el comité |
| Presupuesto | $0 de desembolso; esfuerzo valorado en 21,1 millones (320 h a $60.000 más 10 % de contingencia) | Inversión de 380 millones y operación de 150 millones al año (Anexo D) |
| Tiempo | 8 semanas con 16 h de holgura | 3 meses de integración, 6 de modo sombra y 3 de piloto |

**Fuentes y objetivos del análisis de datos.** Las fuentes son públicas y estructuradas: los estados financieros NIIF y la
carátula de la Superintendencia de Sociedades (datos.gov.co, anuales, unas 30.000 sociedades por año), los cortes mensuales de la
base de procesos de insolvencia (variable objetivo) y, como contexto, la cartera por municipio de la Superintendencia
Financiera. Su calidad se evalúa en la sección 4. La Tabla 6 une cada objetivo del análisis con su técnica y su criterio de
éxito.

*Tabla 6. Objetivos del análisis de datos, técnicas y criterios de éxito*

| Objetivo | Técnica | Datos | Criterio de éxito |
|------------------------|-----------------------|-------------|------------------------|
| O1. Integrar el panel empresa-año con la variable objetivo | Cruce por NIT, unión de cortes, etiqueta por fecha de admisión | NIIF, carátula, insolvencia | Cero estados posteriores a la admisión; conteos iguales al instructivo |
| O2. Estimar la probabilidad de insolvencia a doce meses | Árboles potenciados y logística regularizada, frente a Altman, Ohlson y la regla actual | Nueve razones financieras | Criterios técnicos de la Tabla 14 |
| O3. Convertir la probabilidad en una lista de vigilancia | Corte por capacidad de revisión | Puntajes y deuda financiera | M1, M2 y M3 (Tabla 4) |
| O4. Explicar cada alerta | SHAP y coeficientes | Puntajes y razones | 100 % de alertas con tres factores; utilidad de 4 sobre 5 |
| O5. Vigilar la estabilidad y definir la recalibración | PSI, carta de control, retroprueba anual | Puntajes por año | PSI menor que 0,25; captura sobre el límite de control |

*Fuente: elaboración propia.*

**Limitantes para conseguir los datos.** (i) Solo reportan estados las sociedades vigiladas o que superan los umbrales de la
Superintendencia de Sociedades: 32,7 % de las empresas de la cadena con proceso de insolvencia tienen estados del año previo.
(ii) La base de insolvencia solo publica procesos vigentes y la fecha del auto de admisión solo desde octubre de 2026, por lo que
hay que unir y archivar los cortes. (iii) El portal de la Superintendencia bloquea las descargas desde servicios en la nube como
Colab, así que la extracción se hace desde equipos propios. (iv) Los estados de un año se publican al año siguiente. (v) Los datos
internos del banco (exposición, mora, uso de cupos, garantías) no son públicos: se usan solo en la implementación, mediante el
kit de réplica.

**Planteamiento.** Con el fin de reducir la pérdida esperada de la cartera comercial de la cadena de valor inmobiliaria, la
vicepresidencia de riesgo requiere una lista de vigilancia que identifique, con un año de anticipación y una capacidad de
revisión del 10 % de las empresas, las que tienen mayor probabilidad de ser admitidas a un proceso de insolvencia. Se construye
con estados financieros y procesos de insolvencia públicos de la Superintendencia de Sociedades, en un panel empresa-año
2018-2024; se estima la probabilidad con modelos supervisados validados fuera de tiempo y se elige el que, cumpliendo los
criterios técnicos, anticipe más deuda en riesgo con no más de 32 alertas por insolvencia capturada.

# 3. Estado del arte

La predicción de la quiebra empresarial empezó con modelos de razones financieras de un solo periodo: el análisis
discriminante de Altman (1968), reformulado para empresas no manufactureras y mercados emergentes con el Z″ (Altman, Hartzell y Peck, 1995), y
la regresión logística de Ohlson (1980). Shumway (2001) mostró que tratar el panel empresa-año como un modelo de riesgo en
tiempo discreto (una logística sobre todas las observaciones) corrige el sesgo de usar un solo año por empresa; es la base del
modelo explicable de este proyecto. Desde entonces, la comparación entre estadística clásica y aprendizaje automático favorece
a los métodos de árboles fuera de muestra (Barboza, Kimura y Altman, 2017; Jones, Johnstone y Wilson, 2017; Moscatelli et
al., 2019), con la advertencia de evaluarlos con métricas de negocio y no solo de exactitud (Lessmann et al., 2015; Verbraken et
al., 2014).

*Tabla 7. Trabajos recientes y su aporte al proyecto*

| Trabajo | Método y hallazgo | Aporte al proyecto |
|--------------------|----------------------------------------------|-----------------------------|
| Machado, Chen y Osterrieder (2025) | Alerta temprana para clientes comerciales de un banco neerlandés; ocho algoritmos; bosque aleatorio con SHAP; se evitó el 67,6 % de los casos con pérdida | La lista de vigilancia como unidad de decisión; métricas de anticipación y precisión |
| Cascarino, Moscatelli y Parlapiano (2022) | Árboles explicables para el incumplimiento de empresas italianas; liquidez y endeudamiento pesan más en malas condiciones | Explicación por empresa (SHAP) como requisito del comité |
| Caicedo Carrero y Roque (2025) | Modelo de Zavgren en 734 constructoras colombianas (2018-2022): más del 80 % en zona de quiebra | Los modelos genéricos no discriminan en construcción: hace falta reestimar |
| Stein (2005); Blöchlinger y Leippold (2006) | El poder discriminante de un modelo tiene valor económico medible en precio y pérdida | Base del estudio financiero (sección 9) |
| European Banking Authority (2020); Banco Central Europeo (2017); Superintendencia Financiera de Colombia (2008) | Los supervisores esperan indicadores de alerta temprana y listas de vigilancia | Justificación regulatoria del producto |

**Vacío que aborda el proyecto.** No se encontró, para la cadena de valor inmobiliaria en Colombia, un sistema que combine
estados financieros públicos, validación fuera de tiempo sin fuga, una métrica de negocio con capacidad de revisión fija y un
plan de monitoreo y recalibración.

# 4. Datos: calidad, preparación y entendimiento

Antes de modelar hay que saber si los datos públicos alcanzan para responder la pregunta de negocio. La respuesta es sí, con
tratamiento: ninguna fuente sirve tal como se publica, pero una vez limpias permiten anticipar la insolvencia con un año de
antelación. Esta sección resume la calidad de las fuentes, la limpieza y lo que muestran los datos limpios; los soportes
técnicos (tablas detalladas y cuadernos) están en el Anexo B.

## 4.1 Calidad de los datos

Se evaluaron las tres fuentes principales y siete complementarias con los criterios de totalidad, consistencia, claridad y
formato, y con las dimensiones de valor del dato: granularidad, edad y acceso (IBM, 2020a, 2020b). La Tabla 8 resume los
hallazgos; el indicador de cada celda está en la Tabla B1 del Anexo B.

*Tabla 8. Calidad de las fuentes de datos*

| Fuente y granularidad | Totalidad | Consistencia | Claridad | Formato | Concordancia con el problema |
|----------------------------------|-----------------------------------|--------------------------------|-------------------------------|----------------------------|----------------------------|
| Estados financieros NIIF (empresa-año-cuenta; 224.598 empresa-año, 2017-2025) | Sin celdas vacías; las cuentas centrales faltan en menos de 1 %, pero otros pasivos financieros faltan hasta en 54,8 % | 15,5 % de las filas son reenvíos de la misma empresa-año-cuenta; NIT 100 % numérico | Tres cuentas de resultados llegan con la tilde dañada y no se pueden pedir por nombre | Formato largo (una fila por cuenta); 0,33 % con corte distinto del 31 de diciembre | Alta: aportan las variables; 12.169 empresas de la cadena |
| Procesos de insolvencia (41 cortes, proceso vigente por corte; 195.303 filas) | Fecha del auto de admisión vacía en 92 % de las filas (solo 2 cortes la publican); tras unir los cortes, 69,6 % de las empresas la tiene | 10 esquemas de columnas distintos; el año de apertura cambia entre cortes en 3.742 empresas | El "año de apertura" significa el año del acuerdo en las reorganizaciones en ejecución, no el de la admisión | 23 formatos de fecha; "N/D" y números de acta en 1.277 filas | Alta: da la variable objetivo, pero solo publica procesos vigentes |
| Carátula (empresa-año-concepto) | CIIU en 95,7 % de las empresas con NIIF | 7.122 empresas cambian de CIIU entre años; coincide con la base de insolvencia en 85,1 % | El CIIU vigente de cada empresa debe elegirse entre años | Código y descripción en un mismo campo ("F4290 - Construcción...") | Media: necesaria para delimitar la cadena |
| Siete complementarias (Fondo Nacional de Garantías, Superfinanciera, 10.000 empresas más grandes, sujetos obligados) | Hasta 0,36 % de celdas vacías | Una fila duplicada | Códigos propios de departamento | Montos como texto con símbolo de pesos | Baja: cinco son agregadas y no cruzan por empresa; solo contexto |

*Fuente: elaboración propia con datos de Superintendencia de Sociedades (2026a, 2026b) y Superintendencia Financiera (2026).*

**Conclusión por característica.** La *totalidad* es suficiente en las cuentas que usa el modelo, y los vacíos de otros pasivos
financieros se tratan como "sin deuda financiera". La *consistencia* exige quitar reenvíos y unir cortes, pero el NIT permite
cruzar sin errores. La *claridad* es el problema más serio para el negocio: si se toma el año de apertura como fecha del
evento, el modelo aprende de empresas que ya estaban en insolvencia (por eso la etiqueta usa la fecha del auto de admisión). El
*formato* solo exige homologar al leer (tildes, fechas, códigos CIIU). En *edad*, los estados del año t se publican en t+1, lo
que fija la anticipación posible; en *acceso*, todo es abierto y se reconstruye en unos 17 minutos con los scripts del
repositorio. **Concordancia:** los datos responden la pregunta para las empresas que reportan a la Superintendencia de
Sociedades, que son 400 de las 1.224 empresas de la cadena con proceso de insolvencia entre 2019 y 2025 (32,7 %); el resto no
reporta estados y queda fuera del alcance, lo que se declara como limitación.

## 4.2 Limpieza

La limpieza se hizo en diez pasos (Tabla 9). Los controles fueron los de rangos válidos, tipos, valores extremos e
interrelaciones entre campos.

*Tabla 9. Cascada de limpieza: filas, empresas y eventos tras cada paso*

| Paso | Operación | Filas | Empresas | Eventos | Por qué |
|--------|-----------------------|---------|-----------|----------|--------------------------|
| 1 | Insolvencia: una fila por empresa (primera entrada en los 41 cortes) | 195.303 a 8.234 | 8.234 | — | Cada corte repite los procesos vigentes |
| 2 | NIIF: último radicado por empresa, año y cuenta | 224.598 | 39.311 | — | Se eliminan 543.868 filas de balance (15,7 %) y 321.018 de resultados por reenvío |
| 3 | Solo la cadena de valor inmobiliaria | 72.526 | 12.244 | — | Alcance: CIIU 41, 42, 43 y 68 y 16 de proveedores |
| 4 | Años 2018-2024 | 63.561 | 12.002 | 400 | 2015-2016 usan otros conceptos; 2025 no tiene año siguiente observado |
| 5 | Activos mayores que cero | 63.557 | 12.001 | 400 | Sin activos no hay razones |
| 6 | Etiqueta: admisión en t+1 por la fecha del auto de admisión | 63.557 | 12.001 | 400 | Con el año de apertura eran 458 eventos, 58,5 % ya admitidos en el año de sus estados |
| 7 | Extremos acotados en los percentiles 1 y 99 | 63.557 | 12.001 | 400 | Se acota sin eliminar filas |
| 8 | Margen y cobertura: mediana más indicador de faltante | 63.557 | 12.001 | 400 | El vacío significa "sin ventas" o "sin deuda" |
| 9 | Sin vacíos en las siete razones básicas | 62.668 | 11.925 | 395 | Faltan cuentas esenciales del balance |
| 10 | Sin estados del año del evento en adelante | 60.263 | 11.565 | 395 | Esos estados no existían en la fecha de la alerta |

*Fuente: elaboración propia con datos de Superintendencia de Sociedades (2026a, 2026b). Detalle en el Anexo B.*

**Causas de cada decisión.** Los *reenvíos* se resolvieron con el último radicado, que es la versión vigente del estado. Los
*cortes* se unieron porque la base solo publica procesos vigentes: con el corte de julio de 2026 quedaban 5.601 empresas y con
los 41 cortes se recuperan 8.234 (+2.633; para las aperturas de 2018, 705 frente a 120). La *fecha del evento* se corrigió porque
el año de apertura es posterior al de la admisión en 11,6 % de las empresas con ambas fechas; 332 de los 395 eventos tienen fecha
de admisión y los 63 restantes usan el año de apertura. Los *extremos* se acotaron en vez de eliminarse, porque las razones
tienen colas absurdas (liquidez máxima de 7.427.874 con mediana de 2,36) y borrar esas filas podía sacar eventos: el recorte
afecta **636 valores por cola en cada razón** (1 % de las 63.557 filas del paso 7), menos en margen y cobertura por sus vacíos.
El patrimonio negativo (3,53 % de las filas) no se tocó, porque es una señal real de riesgo. Para los *vacíos* se compararon las
tres alternativas: la eliminación general habría sacado cerca de un tercio del panel y sesgado el modelo hacia las empresas
endeudadas; la imputación por regresión inventaría una cobertura para empresas sin gasto financiero, y la aleatoria añadiría
ruido; por eso se imputó con la mediana más un indicador de faltante. Las siete razones básicas sí se eliminan cuando faltan
(889 filas y 5 eventos).

**Corrección de fuga.** En la versión anterior del análisis, los percentiles del recorte y las medianas de imputación se
calculaban con todo el panel, lo que deja entrar información de los años de prueba. Ahora los pasos 7 y 8 se ejecutan **dentro
de cada ventana de validación, con las estadísticas de los años de entrenamiento**, y se aplican sin cambios al año de prueba
(sección 7). El efecto sobre el desempeño fue menor que 0,001 de AUC, así que las conclusiones se mantienen, ahora sin fuga.

**Panel resultante.** 60.263 empresa-año de 11.565 empresas con 395 eventos. El panel que usa el modelo tiene 60.266 empresa-año,
11.568 empresas y 396 eventos: cuando la carátula no trae CIIU usa el de la base de insolvencia; todas las cifras de las
secciones 4.3 a 9 usan este último. La prevalencia es de 0,66 %, con entre 41 y 76 eventos por año, suficiente para un modelo
supervisado validado año por año.

## 4.3 Entendimiento de los datos

Se aplicaron ocho de las nueve técnicas de entendimiento de INFORMS (2014); la reducción de dimensiones se evaluó y se descartó
(Tabla B3, Anexo B). Cada resultado se justifica frente al problema de negocio y sus requerimientos:

- **Los datos contienen la señal que pide la pregunta de negocio.** En el año anterior a la admisión, las empresas que caen
  tienen un apalancamiento mediano de 0,72 frente a 0,41, deuda financiera sobre activos de 0,21 frente a 0,003, efectivo de
  0,4 % frente a 2,2 % de los activos y ROA de −0,5 % frente a 1,4 %; las nueve razones difieren con p < 0,001 (Mann-Whitney)
  (Figura 1). Esto hace viable el enfoque predictivo (requerimientos U1 y U2).
- **El riesgo se concentra donde lo esperaba el alcance.** Las tasas más altas están en obras civiles (1,38 %) y en los
  proveedores de materiales (1,33 %) y de ingeniería y maquinaria (1,29 %), frente a 0,19 % de las inmobiliarias; los proveedores
  aportan 100 de los 396 eventos con una tasa de 1,12 % frente a 0,58 % del núcleo. Esto sustenta haber ampliado el alcance a la
  cadena (cambio CC-02, sección 5).
- **Hay un perfil de riesgo explicable para el comité.** Con k-medias, el perfil de empresas endeudadas y casi sin efectivo reúne
  el 34,3 % de las observaciones y el 78,5 % de los eventos (tasa de 1,50 %), lo que da al comité una lectura simple de por qué
  aparece una alerta (B1).
- **Las variables son pocas, defendibles y no redundantes.** Las más fuertes por sí solas son el apalancamiento (AUC de 0,74), el
  ROA (0,73), la deuda financiera (0,73) y el efectivo (0,70); ningún par supera 0,7 de correlación de Spearman y hacen falta 6 de
  9 componentes para el 80 % de la varianza, así que se conservan las nueve razones interpretables en lugar de componentes que
  el comité no podría leer (R2 y R4).
- **El tamaño revela un límite de cobertura.** Las empresas más grandes tienen tasa de 1,09 % frente a 0,40-0,69 % de las
  intermedias, probablemente porque las pequeñas salen del mercado sin pasar por la Superintendencia; refuerza la limitación de
  cobertura (B2). La validación fuera de tiempo de estas variables se presenta en la sección 7.

![Figura 1. Razones financieras del año t según si la empresa es admitida a insolvencia en t+1.](../guia4/figuras/f02_cajas_razones.png)

**Qué obligó a iterar.** La preparación cambió decisiones anteriores en cuatro puntos: la etiqueta pasó al auto de admisión
(de 458 a 400 eventos, más confiables); se unieron los cortes para corregir el sesgo de supervivencia; la meta de cobertura se
redefinió como cobertura de quienes reportan (32,7 % de los procesos de la cadena), y el recorte y la imputación se movieron
dentro de cada ventana para eliminar la fuga.

# 5. Riesgos del proyecto

**Método.** Los riesgos se desplegaron en una estructura de desglose de riesgos (RBS) de tres niveles orientada a la fuente del
riesgo (Hillson, 2002). El nivel 1 adapta los factores del curso (datos, calidad, entregables, tiempo, gente, costos y
tecnología, contrato y legal) y agrega el entorno regulatorio, como en el ejemplo de Chapman (2001); el nivel 2 agrupa 13 tipos
de riesgo y el nivel 3 contiene 26 riesgos concretos, cada uno con su evidencia en los datos (Figura 2). Datos y calidad tienen
más ramas porque en un proyecto de analytics el riesgo se concentra en la variable objetivo y en la validez de la evaluación.
Cada riesgo de nivel 3 se valoró con un análisis de modo y efecto de falla (AMEF): severidad y detección con las escalas del
curso y ocurrencia adaptada al horizonte del proyecto (de menos de 5 % a más de 80 % o ya observado en los datos);
RPN = severidad × ocurrencia × detección, alto desde 500 y medio desde 125. Como segunda metodología se usó el registro de
riesgos del curso (probabilidad × impacto en horas de retrabajo): la correlación de Spearman con el RPN es de 0,86 y los cinco
riesgos más altos son los mismos en ambas, así que la prioridad no depende del método. La AMEF completa está en el Anexo G.

![Figura 2. RBS del proyecto, niveles 0 a 2, con el número de riesgos de nivel 3 y el RPN máximo de cada rama.](figuras/a05_rbs.png)

**Riesgos altos y plan de respuesta.** De los 26 riesgos, 5 son altos, 15 medios y 6 bajos. Las acciones para los cinco altos
se replantearon para que sean realizables con los recursos del proyecto (cuatro personas, datos públicos, $0 de desembolso): las
que dependían del banco, como el modo sombra o la validación con datos internos, pasan a la implementación y quedan declaradas
como limitación de esta etapa (Tabla 10).

*Tabla 10. Riesgos altos: acción realizable, estado al 25 de noviembre de 2026 y RPN residual*

| ID | Riesgo | RPN | Acción dentro de los recursos del proyecto | Responsable | Estado | RPN residual |
|----------|------------------------|---------|--------------------------------------|-----------------|--------------------|--------------|
| 3.1.1 | La mejor detección no se traduce en pérdida evitada | 576 | Retroprueba frente a la regla actual, Altman y Ohlson; deuda anticipada incremental; estudio financiero con escenarios | Camilo y Pablo | Cerrada (secciones 7 y 9) | 9×5×4 = 180 |
| 1.1.2 | Sesgo de supervivencia: la base solo publica procesos vigentes | 560 | Unir los cortes publicados y archivar cada corte nuevo | Miguel Ángel | Cerrada: 41 cortes, +2.633 empresas | 8×7×3 = 168 |
| 1.1.1 | Etiqueta tardía: el año de apertura es el del acuerdo | 540 | Etiqueta con la fecha del auto de admisión y exclusión de los estados desde ese año, con prueba automática | Miguel Ángel y Camilo | Cerrada (sección 4.2) | 9×3×2 = 54 |
| 2.1.1 | Fuga de información por fecha | 504 | Fecha de disponibilidad igual a la de radicación; recorte e imputación dentro de cada ventana | Camilo | Cerrada: el AUC cambia menos de 0,001 | 9×3×2 = 54 |
| 2.1.2 | Pocos eventos por año (41 a 76) | 504 | Intervalos por remuestreo, M1 con la mediana anual y 2025 como prueba adicional en la construcción | Camilo | Cerrada en la evaluación; se confirma con 2025 | 8×7×4 = 224 |

*Fuente: elaboración propia.*

**Correcciones a la valoración.** En dos riesgos la detección no era coherente con la escala, que reserva 9 y 10 para la ausencia
de controles. Los proyectos en patrimonios autónomos (1.2.3, sin controles) y las empresas que dejan de reportar antes del evento
(1.2.4, sin control sistemático) pasan a detección 9 y su RPN sube a 378 (7×6×9 y 6×7×9), los dos más altos entre los medios.
Sus acciones entran en la semana 2 de la construcción: contar los patrimonios autónomos que aparecen en la base de insolvencia
como señal de la cadena y crear la variable "sin reporte reciente" con el último estado disponible. Además, el cambio de régimen
(2.2.2) ya se materializó en 2024 y la carta de control lo detectó (sección 8), lo que confirma que su acción, el monitoreo
anual, funciona.

**Control de cambios del alcance.** El alcance creciente es en sí un riesgo (7.2.1), así que cada cambio quedó registrado (Tabla 11).

*Tabla 11. Registro de control de cambios del alcance*

| Cambio | Fecha | Motivo | Impacto | Decisión |
|--------------------------------|-----------|-----------------------------------------|---------------------|---------------------|
| CC-01. De una plataforma de cuatro componentes a la alerta temprana de insolvencia | 25 oct 2026 | Solo la alerta tiene un resultado observable con datos públicos; el valor de referencia tuvo un error mediano de 52,4 %, igual al de la mediana municipal | Alcance más estrecho; mismo patrocinador y misma pregunta de negocio | Aprobado por el equipo |
| CC-02. De constructoras e inmobiliarias a la cadena de valor inmobiliaria (más 16 actividades de proveedores) | 1 nov 2026 | Viabilidad: pasar de 60 eventos de prueba a 396; los proveedores tienen tasa de 1,12 % frente a 0,58 % del núcleo | Mismas fuentes, plan y recursos | Aprobado por el equipo |
| CC-03. Entrenar con todas las industrias | Propuesto el 1 nov 2026 | Más eventos para entrenar (con AUC similar) | Ampliaría los datos y la validación | No aprobado: no forma parte del alcance; se reevalúa solo si la prueba con 2025 lo justifica |

*Fuente: elaboración propia.*

**Qué se atiende en esta etapa y qué queda para después.** En la etapa académica y en la construcción se atienden todos los
riesgos de datos y de validez de la evaluación (etiqueta, cortes, fuga, pocos eventos, calibración, documentación). Tres riesgos
dependen del banco y se atienden en la implementación (sección 11): la validación con datos internos exigida por el SARC y la
NIIF 9 (8.1.1), el modo sombra y el piloto que demuestran la pérdida evitada (parte de 3.1.1) y el cruce con los fideicomisos
que financia el banco (parte de 1.2.3). En esta etapa se declaran como limitaciones.

# 6. Enfoque analítico y preselección de modelos

**Enfoque.** La elección del enfoque es un proceso iterativo (INFORMS, 2014). El problema es **predictivo**: se necesita anticipar un evento futuro (la admisión a insolvencia en t+1) para
decidir hoy a quién revisar. El análisis **descriptivo** ya se hizo en la preparación de los datos (prevalencia, perfiles,
segmentos) y sirve para fijar líneas base y explicar resultados; el **diagnóstico** se cubre con la explicación de cada alerta
(qué razones la producen); el componente **prescriptivo** se limita a una regla de decisión, no a un modelo de optimización:
el tamaño de la lista se fija por la capacidad de revisión y se ajusta con la curva de captura frente a alertas por evento
(Figura 3). Un enfoque prescriptivo completo (por ejemplo, asignar acciones por empresa minimizando la pérdida esperada)
requiere datos internos de exposición y garantías, y queda como siguiente nivel.

**Factores de selección del método.** Se eligieron métodos que cumplen cuatro condiciones: (i) **exactitud en eventos raros**
(0,66 % de prevalencia, 41 a 64 eventos por año de prueba), (ii) **relevancia** frente a la decisión (ordenar con capacidad
fija), (iii) **explicabilidad** ante el comité y el supervisor (requerimiento básico B1; SARC y SR 11-7 de Board of Governors of the Federal Reserve System, 2011) y (iv) **viabilidad**
con el número de eventos (se descartan las redes profundas).

*Tabla 12. Modelos preseleccionados*

| Papel | Modelo | Por qué |
|-------------|---------------------------------------|-------------------------------------------------|
| Candidato principal | Árboles potenciados por gradiente (profundidad 3, 300 iteraciones, pesos balanceados) con explicación SHAP (Lundberg y Lee, 2017) | Captura relaciones no lineales entre razones (Barboza et al., 2017; Jones et al., 2017); en la retroprueba es el único que cumple las tres metas de negocio y el más estable en 2024 |
| Alternativa explicable | Regresión logística regularizada de riesgo discreto (Shumway, 2001) | Coeficientes que el comité lee directamente; anticipa más deuda en la mediana (89 %); campeón de respaldo y referencia de validación |
| Líneas base | Z″ de Altman, Hartzell y Peck (1995), O-score de Ohlson (1980) con sus coeficientes originales y regla de apalancamiento | Representan la práctica actual y la literatura clásica; miden la mejora |

**Cómo se elige el modelo final.** Las métricas técnicas son condición mínima y la de negocio decide (Verbraken et al., 2014):
entre los modelos que cumplen los criterios técnicos (Tabla 14), gana el que maximiza la deuda en riesgo anticipada (M1) con no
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

*Tabla 13. Retroprueba de origen móvil 2020-2024 sin fuga (cadena de valor inmobiliaria; 396 eventos en 7 años, 271 en los años de prueba)*

| Modelo | AUC [IC 95 %] | AUC-PR | Captura en el 10 % [IC 95 %] | Alertas por evento | M1 mediana |
|----------------|---------------|---------|-------------|---------|-------------|
| Árboles potenciados (candidato) | 0,857 [0,836-0,877] | 0,068 | 56,5 % [51,0-62,8] | 30,4 | 83 % |
| Logística regularizada (alternativa) | 0,832 [0,809-0,854] | 0,054 | 49,1 % [43,4-55,1] | 35,0 | 89 % |
| Regla de apalancamiento (proceso actual) | 0,760 | 0,029 | 31,0 % | 55,3 | 67 % |
| O-score de Ohlson | 0,731 | 0,016 | 27,7 % | 62,0 | 10 % |
| Z″ de Altman | 0,723 | 0,023 | 31,0 % | 55,3 | 49 % |

*Fuente: elaboración propia con datos de la Superintendencia de Sociedades. AUC y AUC-PR ponderados por el número de eventos de
cada año. Detalle y gráfica por año en el Anexo C.*

*Tabla 14. Criterios técnicos (condición mínima) y su cumplimiento*

| Criterio | Meta | Árboles | Logística |
|-------------|--------------------|---------------------|--------------|
| AUC | 0,80 o más, límite inferior del IC de 0,75 o más | Cumple (0,857; 0,836) | Cumple (0,832; 0,809) |
| AUC-PR | 4 veces la prevalencia (0,026) o más | Cumple (0,068) | Cumple (0,054) |
| Mejora sobre las líneas base | AUC por encima de Altman y Ohlson | Cumple (+0,13) | Cumple (+0,10) |
| Calibración | Brier menor que el de la tasa base; pendiente entre 0,8 y 1,2 | Brier 0,0057 frente a 0,0058, pero pendiente 0,52: **no cumple todavía**; se recalibra con regresión isotónica en la ventana de validación | Cumple (Brier 0,0057 frente a 0,0058; pendiente 1,04) |
| Estabilidad | PSI menor que 0,25 | Cumple (máximo 0,02) | Cumple (máximo 0,02) |

**Punto de operación.** El tamaño de la lista es una decisión de negocio, no del modelo. La Figura 3 muestra el intercambio:
con la lista del 10 % (unas 930 empresas de la cadena al año) el candidato captura el 56,5 % de las insolvencias con 30,4
alertas por evento; con el 7,5 % capturaría el 51,7 % con 24,9. La lógica de la regla de decisión es: *el comité fija la
capacidad; el modelo ordena; la lista se recorta donde las alertas por evento llegan a 32*.

![Figura 3. Insolvencias capturadas frente a alertas revisadas por cada una, según el tamaño de la lista.](figuras/a02_punto_de_operacion.png)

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
**mejorar** (recalibrar o reentrenar) y **controlar** con la hoja de la Tabla 15.

*Tabla 15. Hoja de control del sistema de alerta*

| Qué se mide | Cada cuánto | Referencia y límite | Quién revisa | Acción si se sale | Cómo se verifica |
|-----------------------|-------------|------------------------|---------------|---------------------|-----------------|
| Captura de insolvencias en la lista (M2) | Anual, al cerrar el año de eventos; seguimiento mensual con los cortes | Carta p: línea central 54,8 %; alerta bajo 2 sigma (42 % con 64 eventos); acción bajo 3 sigma (36 %) | Analista de modelos; comité de riesgo | Bajo 2 sigma: análisis de causa; bajo 3 sigma o dos años seguidos bajo 2 sigma: reentrenar | Retroprueba del año con el código versionado |
| AUC y AUC-PR | Anual | AUC 0,80; AUC-PR 4 veces la prevalencia | Validación independiente | Revisar variables; recalibrar | Informe de validación |
| Alertas por evento (M3) | Trimestral | 32 o menos | Comité de riesgo | Ajustar el tamaño de la lista | Curva de la Figura 3 actualizada |
| Estabilidad de la población (PSI del puntaje y de cada razón) | Cada publicación de estados (anual) y cada corte de insolvencia | 0,10 alerta; 0,25 acción | Analista de modelos | Sobre 0,25: revisar datos y reentrenar | Reporte de PSI por variable |
| Calibración (eventos esperados frente a observados) | Anual | Pendiente entre 0,8 y 1,2 | Analista de modelos | Recalibrar con Platt (1999) | Prueba de Hosmer y Lemeshow (2013) o pendiente |
| Calidad de datos (conteos, columnas, NIT sin cruce, fechas de admisión faltantes) | Cada descarga | Conteos esperados del instructivo; cobertura de fecha de admisión 95 % o más | Ingeniero de datos | Detener la actualización y corregir | Pruebas automáticas del cargue |
| Uso de la lista (alertas atendidas, decisiones tomadas) | Mensual | 75 % de las alertas altas atendidas en 30 días | Líder funcional | Capacitación y ajuste del flujo | Bitácora del comité |
| Deuda en riesgo anticipada (M1) | Anual | 10 puntos sobre la regla actual | Patrocinador | Revisar el valor del sistema | Retroprueba de deuda |

**Carta de control de la captura.** Como la captura es una proporción (insolvencias capturadas sobre insolvencias del año), se
controla con una **carta p**. Los límites salen de la historia estable 2021-2023 (54,8 % de captura) y su ancho depende del
número de eventos del año. Aplicada a la retroprueba de la alternativa logística, la carta marca 2024 por debajo del límite de
alerta (37,5 % frente a 42,4 %): es exactamente la señal que habría llevado a revisar el modelo un año antes de que la caída se
viera en pérdidas.

![Figura 4. Carta de control p de la captura en la retroprueba.](figuras/a03_carta_control_captura.png)

**Recalibración y reentrenamiento.** Se distingue entre **recalibrar** (reestimar los parámetros con los años nuevos,
manteniendo variables y enfoque) y **revalidar** el enfoque: si al recalibrar cambia de forma fundamental uno o dos supuestos
clave (por ejemplo, la relación entre apalancamiento e insolvencia, o la definición del evento), el modelo se valida otra vez
frente al problema de negocio antes de volver a usarse. El reentrenamiento ordinario es anual, cuando Supersociedades publica
los estados del año anterior (julio); el extraordinario lo dispara la hoja de control. Cada versión queda en el repositorio con
su informe.

**Control del proyecto.** Además del modelo, se controla el proyecto de construcción con las métricas de desempeño de la Tabla 2 (tiempo, esfuerzo, costo, alcance, calidad de datos y reproducibilidad), revisadas en la reunión semanal; una desviación de horas mayor que 10 % o un hito atrasado se compensa con la holgura de la semana 8.

# 9. Cierre

El cierre convierte el modelo en algo que el banco usa y mantiene. Tiene cinco componentes.

**1. Aceptación formal del producto.** Se firma un acta de aceptación cuando el modelo pasa la prueba de aceptación, que es la
lista de criterios de las Tablas 2 y 7 medida con la prueba final (2025) y con el modo sombra. La lista de cuestiones a
corregir que entregue el patrocinador se cierra antes del acta; el monitoreo de la sección 8 durante la construcción busca que
esa lista sea corta. Se verifica también que **los resultados siguen respondiendo la pregunta original**: priorizar con
capacidad fija para reducir la pérdida.

*Tabla 16. Coherencia de los resultados con los requerimientos (prueba de aceptación)*

| Requerimiento | Criterio de aceptación | Evidencia hoy |
|------------------|--------------------|--------------|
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

*Tabla 17. Resultado del estudio financiero (millones de pesos)*

| Indicador | Escenario base |
|-----------------|-----------|
| Beneficio anual (pérdida evitada) | 2.581 |
| Costos anuales (operación, revisión y falsas alarmas) | 597 |
| Flujo neto anual | 1.984 |
| VPN a 5 años (13 %) | 4.711 |
| TIR | 167 % |
| Relación beneficio/costo | 3,3 |
| Recuperación de la inversión | 15 meses desde la inversión |

La conclusión no depende de un supuesto optimista: el VPN es positivo desde una adopción del 14 % y en todos los
escenarios de pérdida dado el incumplimiento (30 % a 60 %) y de participación del banco (6 % a 20 %) (Figura 5). Lo que sí
mueve el resultado es la **adopción**, por eso el cierre insiste en el entrenamiento y en medir el uso de la lista. El año
2020 se deja fuera de la base porque una sola obra civil concentra el 92 % de la deuda de ese año; con el candidato,
incluirlo casi no cambia el resultado (VPN de 4.542 millones), porque ese caso no quedó en su lista.

![Figura 5. Sensibilidad del VPN a la adopción y a la fracción de pérdida mitigable.](figuras/a04_sensibilidad_vpn.png)

**5. Satisfacción y lecciones aprendidas.** Al final del piloto se mide la satisfacción de los interesados con la encuesta de
Kano aplicada al inicio (los requerimientos básicos deben quedar cumplidos y los unidimensionales, mejor que la línea base) y
con la calificación de utilidad de las explicaciones (4 de 5 o más). Se registran las lecciones aprendidas y se comunican los
beneficios medidos (pérdida evitada frente al grupo de control), porque mostrar el valor logrado es lo que consigue apoyo para
los siguientes proyectos de analytics del banco. El cierre contractual y financiero termina con el balance del presupuesto y
la entrega formal del repositorio, los manuales y el plan de mantenimiento.

# 10. Beneficios esperados revisados

> **POR COMPLETAR. Beneficios esperados revisados (una página).** Revisar los beneficios planteados al inicio con lo que hoy se sabe:
> cuantitativos (pérdida evitada, VPN y relación beneficio/costo de la Tabla 17 y el Anexo D; comparar con el 77 % de deuda
> anticipada que se esperaba con 60 eventos y explicar por qué la cifra nueva es más confiable); operativos (30 alertas por
> insolvencia capturada en lugar de 55; 56,5 % de las insolvencias con aviso en lugar de 31 %); cualitativos (seguimiento
> preventivo, cumplimiento del SARC y la NIIF 9, decisiones explicables, capacidad replicable); beneficios que ya no se esperan
> (valor de referencia de inmuebles e índice territorial) y quién gana y quién asume costos.

# 11. Cronograma ajustado

El cronograma de la carta del proyecto se ajusta en tres sentidos: (i) la etapa académica ya terminó y se compara lo planeado
con lo real; (ii) la **construcción del modelo no se programa dentro de este curso**, sino en el siguiente (8 semanas), y (iii) la
implementación en el banco se planea como una etapa aparte, sujeta a la aprobación del patrocinador. Las fechas de la
construcción suponen que el siguiente curso empieza el 18 de enero de 2027; si cambia, el plan se desplaza completo.

El avance real de la etapa académica frente a lo planeado está en el Anexo F: todas las entregas se hicieron en su fecha; el
alcance se ajustó dos veces por control de cambios (sección 5) y las correcciones de la etiqueta y de la unión de cortes
consumieron la holgura prevista.

*Tabla 18. Construcción del modelo (siguiente curso, supuesto: 18 de enero a 14 de marzo de 2027; 320 h)*

| Semana (fechas) | Actividades | Entregable | Hito de revisión | Responsable |
|----------|----------------------------------|---------------|------------------|-------------|
| 1 (18-24 ene) | Descarga de los estados 2025 y de los cortes nuevos; pruebas automáticas de datos | Panel 2018-2025 | Conteos frente al instructivo | Miguel Ángel |
| 2 (25-31 ene) | Etiqueta 2026, variable de ausencia de reporte, diccionario de datos | Panel con etiqueta | Cero estados posteriores a la admisión | Miguel Ángel y Camilo |
| 3 (1-7 feb) | Líneas base (Altman, Ohlson, regla) y logística con origen móvil | Tabla de referencias | Revisión del tutor | Camilo |
| 4 (8-14 feb) | Árboles potenciados, ajuste de hiperparámetros en la ventana de validación | Modelo candidato | Criterios técnicos (Tabla 14) | Camilo |
| 5 (15-21 feb) | Calibración, prueba final con 2025, punto de operación | Informe de evaluación | Selección del modelo con la regla de negocio | Camilo y Pablo |
| 6 (22-28 feb) | Explicaciones SHAP, ficha por empresa, prueba de utilidad con 3 a 5 expertos | Ficha de alertas | Utilidad 4 de 5 o más | Pablo y Diana |
| 7 (1-7 mar) | Documento de estructura inicial, manuales, hoja de control, kit de réplica con datos internos | Documentación | Otro integrante reproduce el modelo sin ayuda | Diana y Miguel Ángel |
| 8 (8-14 mar) | Holgura (16 h), presentación al patrocinador y entrega | Entrega final | Aceptación del patrocinador | Equipo |

*Tabla 19. Implementación en el banco (sujeta a aprobación; abril de 2027 a marzo de 2028)*

| Fase | Fechas | Entregable | Responsable | Criterio para pasar a la siguiente |
|-----------------|---------------|------------------------|--------------------|--------------------|
| Integración y validación independiente | abr-jun 2027 | Modelo en el sistema de seguimiento; informe de validación (Board of Governors of the Federal Reserve System, 2011; SARC) | Tecnología del banco con Miguel Ángel; área de validación de modelos | Validación aprobada |
| Entrenamiento | jun 2027 | Comité, analistas y equipo técnico capacitados | Pablo con el líder funcional de riesgo | 100 % de los usuarios capacitados |
| Modo sombra | jul-dic 2027 | Comparación con el proceso actual | Analista de modelos del banco con Camilo | Criterios de la Tabla 16 con datos internos |
| Piloto campeón-retador | ene-mar 2028 | Resultado contra grupo de control | Vicepresidencia de riesgo | Pérdida o anticipación mejor que el grupo de control |
| Cierre y paso a operación | mar 2028 | Acta de aceptación, manuales, plan de mantenimiento | Diana con el patrocinador | Firma del patrocinador |

Restricciones que respeta el plan: tiempo (8 semanas con 16 h de holgura), presupuesto ($0 de desembolso en la construcción)
y alcance (cadena de valor inmobiliaria; todas las industrias solo si se aprueba el cambio CC-02).

# 12. Conclusiones

> **POR COMPLETAR. Conclusiones (media página).** El problema de negocio y su tamaño; qué demuestran los datos públicos (56,5 %
> de las insolvencias con un año de aviso frente a 31 % del proceso actual, sin fuga); por qué vale la pena (VPN y adopción
> mínima) y qué lo pone en riesgo (adopción, cambio de régimen, datos internos ausentes); qué sigue (construcción y piloto).

# Referencias

Altman, E. I. (1968). Financial ratios, discriminant analysis and the prediction of corporate bankruptcy. *The Journal of
Finance, 23*(4), 589-609.

Altman, E. I., Hartzell, J., & Peck, M. (1995). *Emerging markets corporate bonds: A scoring system*. Salomon Brothers.

Banco Central Europeo. (2017). *Guidance to banks on non-performing loans*. ECB Banking Supervision.

Banco de la República. (2025). *Análisis de la cartera y del mercado inmobiliario en Colombia* (Informe especial de estabilidad financiera, abril de 2025).

Banco Mundial. (2020). *Doing Business 2020: Comparing business regulation in 190 economies*. World Bank.

Barboza, F., Kimura, H., & Altman, E. (2017). Machine learning models and bankruptcy prediction. *Expert Systems with
Applications, 83*, 405-417.

Blöchlinger, A., & Leippold, M. (2006). Economic benefit of powerful credit scoring. *Journal of Banking & Finance, 30*(3),
851-873.

Board of Governors of the Federal Reserve System. (2011). *Supervisory guidance on model risk management* (SR 11-7).

Caicedo Carrero, A., & Roque, D. I. (2025). Application of the Zavgren model for assessing financial insolvency in the
construction industry (2018-2022). *Revista CEA, 11*(26).

Cascarino, G., Moscatelli, M., & Parlapiano, F. (2022). *Explainable artificial intelligence: Interpreting default forecasting
models based on machine learning* (Questioni di Economia e Finanza 674). Banca d'Italia.

Chapman, R. J. (2001). The controlling influences on effective risk identification and assessment for construction design management. *International Journal of Project Management, 19*(3), 147-160.

Departamento Administrativo Nacional de Estadística [DANE]. (2026). *Estadísticas de licencias de construcción (ELIC), agosto de 2026* [Boletín técnico].

European Banking Authority. (2020). *Guidelines on loan origination and monitoring* (EBA/GL/2020/06).

Fondo Nacional de Garantías. (2026). *Siniestros y movilización por intermediario* [Conjuntos de datos t3ws-gv3u, uyn8-gj6s, gpdi-fk5g y xbk8-edux]. Datos Abiertos Colombia.

Forbes Colombia. (2026, 23 de junio). Nuevo gobierno recibirá un sector de vivienda nueva con 33,6 % menos ventas que en 2022.

Hillson, D. (2002). Use a risk breakdown structure (RBS) to understand your risks. En *Proceedings of the Project Management Institute Annual Seminars & Symposium*. Project Management Institute.

Hosmer, D. W., Lemeshow, S., & Sturdivant, R. X. (2013). *Applied logistic regression* (3.ª ed.). Wiley.

IBM. (2020a). Granularity in the data warehouse. En *Building the data warehouse*. O’Reilly.

IBM. (2020b). *The valuation of data*. IBM Garage practices.

INFORMS. (2014). *Certified Analytics Professional (CAP) examination study guide*. INFORMS.

International Accounting Standards Board [IASB]. (2014). *NIIF 9 Instrumentos financieros*. IFRS Foundation.

James, M. (2018). *Project management: A common sense guide to the PMBOK, part one. Framework and schedule*. Momentum Press Engineering.

Jones, S., Johnstone, D., & Wilson, R. (2017). Predicting corporate bankruptcy: An evaluation of alternative statistical
frameworks. *Journal of Business Finance & Accounting, 44*(1-2), 3-34.

Kano, N., Seraku, N., Takahashi, F., & Tsuji, S. (1984). Attractive quality and must-be quality. *Journal of the Japanese Society for Quality Control, 14*(2), 39-48.

Lessmann, S., Baesens, B., Seow, H.-V., & Thomas, L. C. (2015). Benchmarking state-of-the-art classification algorithms for
credit scoring: An update of research. *European Journal of Operational Research, 247*(1), 124-136.

Lundberg, S. M., & Lee, S.-I. (2017). A unified approach to interpreting model predictions. *Advances in Neural Information Processing Systems, 30*, 4765-4774.

Machado, M., Chen, D., & Osterrieder, J. (2025). Forecasting commercial customers' credit risk through early warning signals
data. *Decision Analytics Journal*.

McKinsey & Company. (2012). *First-mover matters: Building credit monitoring for competitive advantage* (McKinsey Working Papers on Risk).

Moscatelli, M., Narizzano, S., Parlapiano, F., & Viggiano, G. (2019). *Corporate default forecasting with machine learning*
(Temi di discussione 1256). Banca d'Italia.

Ohlson, J. A. (1980). Financial ratios and the probabilistic prediction of bankruptcy. *Journal of Accounting Research,
18*(1), 109-131.

Platt, J. (1999). Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods. En *Advances in large margin classifiers* (pp. 61-74). MIT Press.

Roberts, D. R., et al. (2017). Cross-validation strategies for data with temporal, spatial, hierarchical, or phylogenetic
structure. *Ecography, 40*(8), 913-929.

Shumway, T. (2001). Forecasting bankruptcy more accurately: A simple hazard model. *The Journal of Business, 74*(1), 101-124.

Stein, R. M. (2005). The relationship between default prediction and lending profits: Integrating ROC analysis and loan
pricing. *Journal of Banking & Finance, 29*(5), 1213-1236.

Superintendencia de Sociedades. (2026a). *Estados financieros NIIF y carátula* [Conjuntos de datos]. Datos Abiertos Colombia.

Superintendencia de Sociedades. (2026b). *Base de procesos de insolvencia, cortes de diciembre de 2019 a octubre de 2026*
[Conjuntos de datos].

Superintendencia Financiera de Colombia. (2008). *Circular Externa 022 de 2008* (modificación del capítulo II de la Circular Básica Contable y Financiera, SARC).

Superintendencia Financiera de Colombia. (2026). *Saldo de las captaciones y colocaciones por municipios* [Conjunto de datos,
u2wk-tfe3]. Datos Abiertos Colombia.

Verbraken, T., Bravo, C., Weber, R., & Baesens, B. (2014). Development and application of consumer credit scoring models using
profit-based classification measures. *European Journal of Operational Research, 238*(2), 505-513.

# Anexo A. Carta del proyecto ajustada

Carta del proyecto en el formato del curso, ajustada con el alcance, las métricas y el cronograma vigentes.

*Tabla A1. Carta del proyecto*

| Campo | Contenido |
|-----------------|----------------------------------------------------------------------|
| Título del proyecto | Sistema de alerta temprana de insolvencia para la cartera comercial de la cadena de valor inmobiliaria |
| Encargado del proyecto | Diana Marcela Garnica Cortés (líder), con Miguel Ángel Caro Boyacá, Juan Pablo López Agudelo y Camilo Andrés Ruiz Moncada |
| Asesor del proyecto | Vanessa Sierra Luna, tutora asignada por el curso |
| Fecha de presentación y última revisión | 25 de noviembre de 2026 (aprobación del patrocinador: al cierre de la construcción) |
| Contexto | Banco comercial colombiano tomado como escenario de referencia que financia a la cadena de valor inmobiliaria. Cartera comercial del sistema: 414 billones de pesos, 21,4 billones (5,2 %) en categorías C a E (Superfinanciera, junio de 2026); mora de la construcción residencial sobre su promedio de cinco años (Banco de la República, 2025); entre 41 y 76 empresas de la cadena admitidas a insolvencia cada año |
| Planteamiento del problema | El banco detecta el deterioro cuando ya hay mora o una solicitud de insolvencia. Pregunta de negocio: ¿cómo priorizar la revisión de la cartera comercial de la cadena para actuar al menos un año antes de que una empresa entre en insolvencia y reducir la pérdida esperada, con capacidad de revisión limitada? |
| Clientes e interesados | Afectados positivamente: vicepresidencia de riesgo (patrocinador), comité de crédito y analistas de seguimiento (usuarios), validación de modelos, empresas sanas de la cadena y compradores de vivienda. Afectados negativamente o con costo: empresas con alerta (más exigencias), banca comercial (fricción con clientes), tecnología (integración). Detalle en la Tabla 1 |
| Factores críticos de satisfacción (CTQ) | Alertas con pocos falsos positivos (32 o menos por insolvencia capturada); anticipación de un año; explicación de cada alerta con sus tres factores; estabilidad entre años (PSI menor que 0,25) |
| Variables del negocio | Rentabilidad (menos pérdida y provisión); productividad (menos revisiones inútiles); cumplimiento regulatorio (SARC, NIIF 9) |
| Objetivo del proyecto | Construir con datos públicos una lista de vigilancia anual, explicada y validada fuera de tiempo, que identifique con un año de anticipación las empresas de la cadena con mayor probabilidad de insolvencia, y dejar planeados su monitoreo, mantenimiento e implementación |
| Métricas (valor actual → valor objetivo) | M1 deuda en riesgo anticipada: 67 % con la regla actual → 10 puntos más (77 %) y 20 sobre Altman. M2 insolvencias con alerta previa: 31 % → 45 % o más. M3 alertas por insolvencia capturada: 55 → 32 o menos. M5 oportunidad: no existe → 30 días desde la publicación de los estados. M6 cobertura y explicación: no existe → 95 % de quienes reportan y 100 % de alertas explicadas. Umbral de alerta: lista del 10 % más riesgoso (alto: 5 % superior; medio: siguiente 5 %) |
| Alcance | Incluye: lista de vigilancia de las empresas de la cadena que reportan a la Superintendencia de Sociedades, datos públicos 2018-2025, evaluación retrospectiva, ficha de alertas y plan de monitoreo, mantenimiento y cierre. No incluye: integración con los sistemas del banco, datos internos, empresas que no reportan estados, compradores de vivienda ni otras industrias (cambio CC-03 no aprobado) |
| Restricciones | $0 de desembolso; 8 semanas de construcción con 10 h semanales por persona (320 h); sin datos internos del banco; cómputo personal |
| Beneficios | Cuantitativos: pérdida evitada y VPN positivo para el banco de referencia (sección 9); el doble de insolvencias con aviso previo que el proceso actual; menos revisiones inútiles. Cualitativos: seguimiento preventivo; decisiones documentadas ante el supervisor; capacidad replicable |
| Equipo de trabajo y roles | Diana Marcela Garnica Cortés: líder y problema de negocio. Miguel Ángel Caro Boyacá: datos y viabilidad. Camilo Andrés Ruiz Moncada: modelación y validación. Juan Pablo López Agudelo: beneficios, criterios de éxito y documentación |
| Planeación: inicio y planificación (5 oct a 25 nov 2026) | Carta del proyecto (18 oct, Diana); problema de analytics (25 oct, Camilo); riesgos (1 nov, Pablo y Diana); calidad y preparación de datos (15 nov, Miguel y Camilo); anteproyecto (25 nov, equipo). Todo entregado en fecha (Anexo F) |
| Planeación: construcción (18 ene a 14 mar 2027, supuesto) | Semanas 1-2: datos 2025 y etiqueta (Miguel). Semanas 3-5: líneas base, modelos, calibración y prueba con 2025 (Camilo). Semana 6: explicaciones y prueba con expertos (Pablo y Diana). Semana 7: documentación y manuales (Diana y Miguel). Semana 8: holgura de 16 h y entrega (equipo). Detalle en la Tabla 18 |
| Planeación: implementación (abr 2027 a mar 2028, sujeta a aprobación) | Integración y validación (abr-jun); entrenamiento (jun); modo sombra (jul-dic); piloto (ene-mar 2028); cierre y paso a operación (mar 2028). Detalle en la Tabla 19 |

*Fuente: elaboración propia.*

# Anexo B. Soportes técnicos de la calidad, la limpieza y el entendimiento

Soportes técnicos de la sección 4. Los cuadernos que producen cada cifra están en el repositorio del equipo:
`datos/scripts/guia4_calidad_limpieza.ipynb` (calidad y limpieza) y `datos/scripts/guia4_entendimiento.ipynb` (entendimiento);
los datos se reconstruyen con `datos/LEEME_DATOS.md`.

*Tabla B1. Indicadores de calidad por fuente y dimensión*

| Fuente | Dimensión | Indicador | Valor |
|-----------------|--------------|-----------------------|-------------|
| Estados financieros NIIF | Consistencia | Filas que son reenvíos (misma empresa-año-cuenta) | 15,52 % |
| Estados financieros NIIF | Consistencia | NIT con caracteres no numéricos | 0 % |
| Estados financieros NIIF | Totalidad | Celdas vacías | 0 % |
| Estados financieros NIIF | Totalidad | Máximo de empresa-año sin una cuenta (balance / resultados) | 54,8 % / 47,4 % |
| Estados financieros NIIF | Claridad | Cuentas con tildes dañadas | 3 |
| Estados financieros NIIF | Granularidad | Empresa-año distintos (2017-2025) | 224.598 |
| Estados financieros NIIF | Valor | Empresas con estados / de la cadena | 39.311 / 12.169 |
| Insolvencia (41 cortes) | Consistencia | Esquemas de columnas distintos entre cortes | 10 |
| Insolvencia (41 cortes) | Consistencia | Empresas cuyo año de apertura cambia entre cortes | 3.742 |
| Insolvencia (41 cortes) | Totalidad | Vacíos en activo / pasivo / empleos | 7,7 % / 8,3 % / 23,6 % |
| Insolvencia (41 cortes) | Totalidad | Vacíos en la fecha del auto de admisión (cortes que la traen) | 92 % (2 de 41) |
| Insolvencia (41 cortes) | Formato | Formatos distintos de la fecha de admisión | 23 |
| Insolvencia (41 cortes) | Granularidad | Filas (proceso vigente por corte) / empresas distintas | 195.303 / 8.234 |
| Insolvencia (41 cortes) | Valor | Empresas en insolvencia con NIIF / en la cadena | 42,4 % / 888 |
| Insolvencia (41 cortes) | Valor | Empresas recuperadas frente al corte de julio de 2026 | 2.633 |
| Carátula | Consistencia | Empresas que cambian de CIIU / CIIU igual al de insolvencia | 7.122 / 85,1 % |
| Carátula | Formato | Registros CIIU sin código de 4 dígitos tras la extracción | 0 % |
| Carátula | Valor | Empresas con NIIF que tienen CIIU | 95,7 % |
| 10.000 empresas más grandes | Valor | NIT que cruza con los estados financieros | 85,1 % |
| Sujetos obligados | Consistencia / totalidad | Filas duplicadas / celdas vacías | 1 / 0,36 % |
| FNG (4 archivos) y Superfinanciera | Valor | Cruce por empresa | No tienen NIT (agregadas) |

*Fuente: elaboración propia con datos de Superintendencia de Sociedades (2026a, 2026b), Fondo Nacional de Garantías (2026) y Superintendencia Financiera (2026).*

*Tabla B2. Tratamiento de extremos (percentiles 1 y 99, paso 7 de la limpieza, 63.557 filas)*

| Razón | Mínimo antes | Máximo antes | Mínimo después | Máximo después | Valores recortados |
|----------------|---------------|---------------|---------|---------|------------|
| Apalancamiento (pasivo / activo) | 0 | 3.269,1 | 0,002 | 1,61 | 1.272 |
| Liquidez corriente | 0 | 7.427.874 | 0,019 | 547,7 | 1.256 |
| Efectivo / activo | 0 | 1 | 0 | 0,65 | 636 |
| Ganancias acumuladas / activo | −399.999 | 1.943,1 | −1,76 | 0,94 | 1.270 |
| Deuda financiera / activo | 0 | 762,8 | 0 | 0,83 | 636 |
| Tamaño (log de activos) | 0 | 25,6 | 13,2 | 20,2 | 1.272 |
| ROA | −3.342,9 | 5.204 | −0,42 | 0,32 | 1.272 |
| Margen operativo | −475.932 | 22.932.678 | −11,4 | 8,5 | 1.152 |
| Cobertura de intereses | −1.898.356 | 2.293.268 | −599,1 | 2.996,6 | 828 |

*Fuente: elaboración propia. Con dos colas se recortan 636 valores por cola (1.272); efectivo y deuda financiera solo tienen cola superior (su mínimo es 0); margen y cobertura recortan menos por sus vacíos. En el modelo, los límites se recalculan en cada ventana con los años de entrenamiento.*

*Tabla B3. Técnicas de entendimiento de INFORMS (2014): uso y justificación*

| Técnica | ¿Se aplica? | Resultado o razón |
|---------------|-----------|---------------------------------------|
| 1. Filtración | Sí | Cadena, años 2018-2024 y activos positivos: de 224.598 empresa-año a 63.557 |
| 2. Imputación | Sí | Mediana con indicador de faltante en margen y cobertura: el vacío significa "sin ventas" o "sin deuda" |
| 3. Reducción de dimensiones | Evaluada, no se aplica | 6 de 9 componentes para el 80 % de la varianza; los componentes no son explicables ante un comité |
| 4. Extracción de variables | Sí | Nueve razones financieras construidas desde cuentas en formato largo |
| 5. Estadísticas básicas | Sí | Prevalencia de 0,66 %; diferencias significativas en las nueve razones (Mann-Whitney, p < 0,001) |
| 6. Adición de información | Sí | Etiqueta desde 41 cortes, fecha del auto de admisión y sector desde la carátula |
| 7. Segmentación | Sí | Tasas por subsector y por quintil de tamaño: de 0,19 % a 1,38 % |
| 8. Variables más importantes | Sí | AUC univariado, coeficientes estandarizados e importancia por permutación |
| 9. Clasificación o agrupación | Sí | K-medias (cuatro perfiles financieros) y regresión logística con origen móvil |

*Fuente: elaboración propia con base en INFORMS (2014).*

![Figura B1. Tasa de insolvencia por subsector y por quintil de tamaño.](../guia4/figuras/f03_tasa_por_segmento.png)

# Anexo C. Resultados de la retroprueba por año

![Figura C1. Desempeño por año de prueba de los modelos preseleccionados y de las líneas base.](figuras/a01_modelos_por_anio.png)

*Tabla C1. Resultados por año (origen móvil, sin fuga). M1: deuda financiera de las empresas con evento que estaba en la lista.*

| Año de prueba | Eventos (entrenamiento) | Modelo | AUC | AUC-PR | Captura 10 % | Alertas por evento | M1 |
|--------|-----------------|------------|--------|---------|---------------|---------|--------|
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
|--------|--------|----------------|---------|-------------|---------|
| 2020.0 | 0,43 % | 0,62 | -1,1 % | 24 % | 0,020 |
| 2021.0 | 0,47 % | 0,73 | -0,5 % | 18 % | 0,017 |
| 2022.0 | 0,61 % | 0,76 | -0,5 % | 21 % | 0,013 |
| 2023.0 | 0,68 % | 0,75 | -3,2 % | 19 % | 0,006 |
| 2024.0 | 0,74 % | 0,70 | 0,2 % | 23 % | 0,005 |

*Calibración (Platt, ajustada en el entrenamiento):* logística, Brier 0,0057 frente a 0,0058 de la tasa base, pendiente 1,04 y 293 eventos esperados frente a 271 observados; árboles, Brier 0,0057, pendiente 0,52 y 286 esperados.

# Anexo D. Supuestos y escenarios del estudio financiero

*Tabla D1. Supuestos*

| Supuesto | Valor | Fuente o razón |
|-------------------|----------|---------------------------------------|
| Participación del banco en la cartera de la cadena | 12 % | Banco grande de referencia; sensibilidad de 6 % a 20 % |
| Pérdida dado el incumplimiento | 45 % | Rango de 30 % a 60 %; recuperación de 68,7 centavos por dólar en Colombia (Banco Mundial, 2020) implica cerca de 31 % |
| Fracción de la pérdida mitigable al actuar un año antes | 20 % | Rango de 10 % a 30 %; McKinsey (2012) reporta reducciones de provisiones de 10 % a 20 % con mejor monitoreo |
| Adopción (alertas sobre las que el comité actúa) | 75 % | Sensibilidad de 25 % a 100 % (Figura 5) |
| Revisión de cada alerta | 6 h a $60.000 | Tarifa usada en todo el proyecto |
| Costo de una falsa alarma | $5 millones | Margen perdido por cupos reducidos o garantías pedidas sin necesidad |
| Inversión inicial | $380 millones | Integración y tablero 120; validación independiente 60; ajuste con datos internos 80; modo sombra 45; manuales y capacitación 35; gestión 40 |
| Operación anual | $150 millones | Analista de modelos (media jornada) 60; recalibración y validación anual 50; datos y cómputo 20; capacitación continua 20 |
| Tasa de descuento y horizonte | 13 % anual; 5 años | Año 1 sin beneficio (integración, modo sombra y piloto) |
| Deuda incremental anticipada (toda la cadena) | 0,32 billones al año | Retroprueba 2021-2024: candidato menos regla de apalancamiento |

*Tabla D2. Escenarios (millones de pesos)*

| Escenario | Beneficio anual | Flujo neto anual | VPN | TIR | B/C | Recuperación |
|---------------|-----------|--------|--------|--------|--------|---------------|
| Base | 2.581 | 1.984 | 4.711 | 167 % | 3,3 | 15 meses |
| PDI 30 % | 1.721 | 1.124 | 2.446 | 112 % | 2,2 | 18 meses |
| PDI 60 % | 3.441 | 2.845 | 6.976 | 211 % | 4,3 | 14 meses |
| Participación 6 % | 1.290 | 917 | 1.902 | 96 % | 2,3 | 19 meses |
| Participación 20 % | 4.302 | 3.407 | 8.456 | 237 % | 3,9 | 14 meses |
| Costo operación +50 % | 2.581 | 1.909 | 4.447 | 156 % | 2,9 | 16 meses |
| Inversión +50 % | 2.581 | 1.984 | 4.521 | 131 % | 3,0 | 16 meses |
| Incluye 2020 (caso atípico) | 2.517 | 1.920 | 4.542 | 163 % | 3,2 | 15 meses |
| Con la logística (alternativa) | 2.553 | 1.957 | 4.638 | 166 % | 3,2 | 15 meses |

Con una adopción del 25 % y una fracción mitigable del 10 % el VPN es negativo (−238 millones): es el único escenario de la Figura 5 en que el proyecto no se paga.

# Anexo E. Reproducibilidad

Todo lo cuantitativo de las secciones 7 a 9 sale de `datos/scripts/anteproyecto_evaluacion.py` en el repositorio del equipo
(github.com/camilo7100/grupo26-alerta-temprana-insolvencia). Desde la carpeta `datos/`, con los datos descargados según
`datos/LEEME_DATOS.md`, se corre `python -I scripts/anteproyecto_evaluacion.py` (unos 2 minutos); escribe las tablas en
`docs/anteproyecto/tablas/` y las figuras en `docs/anteproyecto/figuras/`. Semilla fija (26) para el remuestreo.

# Anexo F. Avance de la etapa académica

*Tabla F1. Etapa académica: planeado frente a real (5 de octubre a 25 de noviembre de 2026)*

| Fase | Entregable | Fecha | Estado |
|--------------|----------------|---------|-------------|
| Inicio y problema de negocio | Carta del proyecto | 18 oct | Entregado (90 %) |
| Problema de analytics | Planteamiento, Kano, fuentes y estado del arte | 25 oct | Entregado (94 %) |
| Riesgos | RBS y AMEF | 1 nov | Entregado (95 %) |
| Avance | Video de avance | 1 nov | Entregado (91 %) |
| Datos | Calidad, limpieza y entendimiento | 15 nov | Entregado (100 %) |
| Enfoque, monitoreo y cierre | Anteproyecto | 25 nov | Este documento |
| Presentación | Video final | 26 nov | En preparación |

# Anexo G. RBS y AMEF completas

AMEF de los 26 riesgos de nivel 3 de la RBS, con la detección corregida en 1.2.3 y 1.2.4 y el estado de cada acción al 25
de noviembre de 2026. S: severidad; O: ocurrencia; D: detección; RPN = S × O × D (alto, 500 o más; medio, 125 a 499; bajo,
10 a 124). Las semanas se refieren a la construcción (Tabla 18).

*Tabla G1. AMEF completa*

| ID | Riesgo (modo de falla) | S | O | D | RPN | Nivel | Acción | Responsable | Estado |
|--------|--------------------|--------|--------|--------|--------|--------|-------------------------|-------------|---------------|
| 3.1.1 | La mejor detección no se traduce en pérdida evitada | 9 | 8 | 8 | 576 | Alto | Retroprueba, deuda incremental y estudio financiero | Camilo y Pablo | Cerrada |
| 1.1.2 | Sesgo de supervivencia en la base de insolvencia | 8 | 10 | 7 | 560 | Alto | Unir los 41 cortes y archivar los nuevos | Miguel Ángel | Cerrada |
| 1.1.1 | Etiqueta tardía (año del acuerdo) | 9 | 10 | 6 | 540 | Alto | Fecha del auto de admisión y prueba automática | Miguel Ángel y Camilo | Cerrada |
| 2.1.1 | Fuga de información por fecha | 9 | 8 | 7 | 504 | Alto | Fecha de radicación; recorte e imputación por ventana | Camilo | Cerrada |
| 2.1.2 | Pocos eventos por año | 8 | 9 | 7 | 504 | Alto | Intervalos por remuestreo; M1 en mediana; prueba con 2025 | Camilo | Cerrada; se confirma en la semana 5 |
| 1.2.3 | Proyectos en patrimonios autónomos que no reportan | 7 | 6 | 9 | 378 | Medio | Contar los patrimonios autónomos de la base como señal; declarar la limitación | Miguel Ángel y Diana | Semana 2 |
| 1.2.4 | Empresas que dejan de reportar antes del evento | 6 | 7 | 9 | 378 | Medio | Variable "sin reporte reciente" con el último estado | Miguel Ángel | Semana 2 |
| 2.2.2 | Cambio de régimen y ciclo de vivienda | 7 | 8 | 5 | 280 | Medio | PSI anual, carta de control y reentrenamiento anual | Camilo | En operación (sección 8) |
| 5.1.1 | Modelación concentrada en una persona | 8 | 5 | 7 | 280 | Medio | Repositorio reproducible y revisión cruzada | Diana | Cerrada |
| 2.2.1 | Desbalance de clases | 6 | 8 | 5 | 240 | Medio | Calibración, AUC-PR y umbral por capacidad | Camilo | Cerrada; recalibración en la semana 5 |
| 1.2.2 | Delimitación de los proveedores por CIIU | 6 | 7 | 5 | 210 | Medio | Sensibilidad con y sin los códigos de comercio | Miguel Ángel | Semana 1 |
| 1.3.2 | Desfase de la información anual | 7 | 10 | 3 | 210 | Medio | Medir la anticipación desde la radicación | Camilo | Semana 5 |
| 2.2.3 | Estructuras financieras distintas en la cadena | 6 | 7 | 5 | 210 | Medio | Desempeño por grupo (núcleo y proveedores) | Pablo y Camilo | Semana 5 |
| 3.2.1 | Opacidad del puntaje | 7 | 5 | 6 | 210 | Medio | Ficha con tres factores (SHAP) y prueba con expertos | Pablo | Semana 6 |
| 4.1.1 | Correcciones de datos superan la holgura | 6 | 7 | 5 | 210 | Medio | Prototipos de corrección ya hechos; seguimiento semanal de horas | Diana | Cerrada |
| 7.2.1 | Alcance creciente | 6 | 7 | 5 | 210 | Medio | Control de cambios (Tabla 11) | Diana | En operación |
| 1.3.1 | Cambios de formato en las fuentes | 6 | 8 | 4 | 192 | Medio | Validación automática de conteos y columnas | Miguel Ángel | Semana 1 |
| 8.1.1 | Validación bancaria sin datos internos | 7 | 9 | 3 | 189 | Medio | Kit de réplica; validación en la implementación | Pablo | Limitación declarada |
| 1.2.1 | Cruce parcial: solo reportan algunas empresas | 6 | 10 | 3 | 180 | Medio | Cobertura definida sobre quienes reportan | Pablo | Cerrada |
| 3.2.2 | Exceso de alertas | 6 | 7 | 3 | 126 | Medio | Punto de operación con máximo de 32 alertas por insolvencia | Camilo | Cerrada |
| 5.1.2 | Disponibilidad irregular del equipo | 5 | 6 | 4 | 120 | Bajo | Reunión semanal de 30 minutos | Diana | Monitoreo |
| 1.3.3 | Contexto de vivienda agregado | 4 | 6 | 4 | 96 | Bajo | Usarlo solo como contexto | Pablo | Monitoreo |
| 4.1.2 | Choque con otras entregas | 5 | 6 | 3 | 90 | Bajo | Calendario compartido | Diana | Monitoreo |
| 7.1.1 | Licencias y datos personales | 7 | 3 | 4 | 84 | Bajo | Atribución CC BY-SA 4.0; sin NIT en los entregables | Pablo | Monitoreo |
| 6.1.2 | Límites de la API de datos abiertos | 4 | 6 | 3 | 72 | Bajo | Reintentos y registro de descargas | Miguel Ángel | Monitoreo |
| 6.1.1 | Resultados no reproducibles | 6 | 3 | 2 | 36 | Bajo | Versiones de librerías fijas | Miguel Ángel | Monitoreo |

*Fuente: elaboración propia.*

