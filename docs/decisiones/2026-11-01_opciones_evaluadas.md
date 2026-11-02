# Guía 3: qué piden, qué nos dijeron y opciones para discutir en equipo (1 de noviembre de 2026)

> **Decisión (1 de noviembre de 2026):** el equipo aprobó la **opción A**. Este documento queda como registro de las opciones evaluadas; el estado vigente está en `README.md` y `docs/proyecto.md`.

Documento para la reunión del Grupo 26. No es la entrega: plantea el panorama para que el equipo decida.

## 1. Qué nos dijeron en la Guía 2 (94 %: 54/60, 30/30, 10/10)
1. **Viabilidad del modelo supervisado:** cuántas empresas tienen información financiera suficiente y cuántos eventos de insolvencia hay por año.
2. **Fuga de información:** cada variable debe estar disponible en la fecha de la alerta.
3. **De la alerta a la pérdida:** anticipar deuda en riesgo no reduce por sí solo la pérdida. Hay que decir qué decisión dispara cada alerta y con qué indicadores se mide la mejora frente al proceso actual.
4. **Meta de M1:** recalcularla con validación de origen móvil completa, no con 60 eventos.

Para subir de "Alto" a "Sobresaliente" en el planteamiento faltó una explicación "completa" de cómo los resultados apoyan la pregunta de negocio y una descripción "detallada" de los recursos.

## 2. Qué pide la Guía 3
- **Entregable:** un PDF con la **RBS** (estructura de desglose de riesgos) y la **AMEF** del proyecto propuesto. Vence el domingo de la semana 4 según el calendario descargado, **1 de noviembre de 2026 a las 23:59**. Ese mismo día vence el video de avance del anteproyecto.
- **Parte I, RBS:** riesgos en tres niveles. Nivel 1 son factores como tiempo, gente, costos, entregables, calidad, contrato y datos (se pueden adaptar). Nivel 2 es el tipo de riesgo y nivel 3 el riesgo concreto del proyecto.
- **Parte II, AMEF:** para cada riesgo de nivel 3 se registran:
  - factor de riesgo;
  - modo potencial de falla (con el requerimiento afectado y la fase del proyecto);
  - efectos de la falla;
  - severidad (1-10);
  - causa potencial;
  - ocurrencia (1-10);
  - controles actuales;
  - detección (1-10);
  - RPN = severidad × ocurrencia × detección;
  - acciones recomendadas y responsables con plazo, para los RPN altos.
- **Formato del curso:** `Guia-3-Formatos.xlsx` (Coursera, sección Recursos, "Formatos RBS y AMEF (Guía 3)").
- **Rúbrica:**
  - **Despliegue de riesgos (50 %):** los niveles deben ser coherentes con la naturaleza del proyecto y entre sí.
  - **Ponderación (50 %):** usar dos metodologías (RBS y AMEF) que sean coherentes entre sí. Hay que clasificar por RPN y dar acciones realizables para los riesgos altos, coherentes con otra metodología (por ejemplo, una matriz de probabilidad e impacto).
- **Idea clave:** los comentarios de la Guía 2 son, en sí mismos, riesgos de nivel 3 con RPN alto (pocos eventos, fuga de información, beneficio no demostrado, meta poco robusta). Usarlos así muestra coherencia y responde al evaluador.

## 3. Hallazgo de datos que cambia el panorama
Con la carátula NIIF y la base de insolvencia (corte jul-2026), contando **todas las industrias**:

| Año de apertura | Procesos | Con estados financieros del año previo |
|---|---|---|
| 2017-2020 | 633 | 271 |
| 2021 | 630 | 259 |
| 2022 | 648 | 290 |
| 2023 | 637 | 245 |
| 2024 | 916 | 291 |
| 2025 | 1.055 | 285 |
| 2026 (a julio) | 730 | 161 |
| **Total 2017-2026** | **5.249** | **1.802** |

- **Por macrosector, con estados financieros previos:** servicios 452, comercio 419, manufactura 381, construcción 310, agropecuario 117, transporte 67, minería 55.
- **Universo:** entre 19.000 y 31.000 empresas reportan NIIF cada año (2016-2025).
- **Comparación:** el núcleo de vivienda tenía 169 eventos; todas las industrias dan unos 10 veces más (250 a 290 por año desde 2021). Esto responde de frente al comentario 1.

**Prueba con todas las industrias y validación de origen móvil** (detalle en `datos/LEEME_DATOS.md`):
- **Panel:** 187.622 empresa-año, 37.165 empresas y 1.531 eventos (2018-2024).
- **Modelo:** el AUC va de 0,81 a 0,86 según el año (promedio 0,83, frente a 0,78 de una regla de apalancamiento). Revisando el 10 % más riesgoso detecta el 48 % de las quiebras.
- **Deuda en riesgo anticipada:** 54 % frente a 50 % de la regla simple, y varía por año. El 77 % frente a 31 % de la Guía 2 no se sostiene.
- **Consecuencia:** el valor del proyecto debe argumentarse sobre todo con la detección de eventos y con un diseño de prueba en paralelo, no con una meta de deuda optimista.
- **Fechas:** los estados se radican en el año siguiente al cierre, así que hay que alinear la alerta con la fecha de radicación.

**Tamaño del problema** (Superintendencia Financiera, `u2wk-tfe3`, total nacional, junio de 2026):
- cartera total de 767 billones de pesos;
- cartera comercial de 414 billones;
- cartera comercial en categorías C, D y E de 21,4 billones (5,2 %; 5,8 % en jun-2025 y 5,9 % en jun-2024).

## 4. Cómo cuantificar la mejora (sirve para cualquier opción)
- **Marco:** pérdida esperada = probabilidad de incumplimiento × pérdida dado el incumplimiento × exposición.
- **Pérdida dado el incumplimiento de referencia:** Colombia recuperaba 68,7 centavos por dólar en insolvencia, con 1,7 años de duración (Banco Mundial, *Doing Business 2020*, solo Bogotá; la serie fue descontinuada en 2021). Eso implica una pérdida cercana al 31 % antes del costo del tiempo. Hay que usarla con cautela y hacer sensibilidad entre 30 % y 60 %.
- **Valor de un mejor modelo, con sustento académico:**
  - Stein (2005, *Journal of Banking & Finance* 29(5)) vincula el poder de un modelo (curva ROC) con la fijación de precios y las utilidades del crédito.
  - Blöchlinger y Leippold (2006, *Journal of Banking & Finance* 30(3)) cuantifican el beneficio económico de un modelo de mayor poder discriminante.
  - Verbraken et al. (2014) proponen el beneficio máximo esperado.
  - McKinsey (2012) reporta que un mejor monitoreo redujo provisiones entre 10 % y 20 %.
  - Machado et al. (2025): un sistema de alerta temprana evitó el 67,6 % de los casos con pérdida en un banco neerlandés.
- **Cómo demostrar la mejora frente al proceso actual** (comentario 3):
  - **Retroprueba con origen móvil:** cuánta deuda en riesgo y cuántos eventos habría marcado la lista frente a reglas tipo Altman.
  - **Traducción a pérdida evitada con escenarios:** fracción mitigable de 10 %, 20 % y 30 % y pérdida dado el incumplimiento de 30 % a 60 %.
  - **Diseño de implementación medible:** modo sombra de 6 a 12 meses y luego piloto con grupo de control (campeón contra retador). Se miden la pérdida realizada, la migración de calificación, los días de anticipación y el costo de revisión por alerta.

## 5. Opciones para discutir (cada una con su Guía 3 en un párrafo)
**Opción A. Alerta temprana de insolvencia para toda la cartera comercial (todas las industrias).**
- **Qué es:** el mismo diseño de la Guía 2, ampliado a todas las empresas que reportan a Supersociedades.
- **Ventajas:** resuelve el problema de pocos eventos (1.802) y el dimensionamiento es directo (cartera comercial de 414 billones). Es la ruta de menor cambio y mayor solidez estadística.
- **Su RBS:**
  - **Datos:** sesgo de supervivencia en la base de insolvencia (solo procesos vigentes); fecha de apertura solo anual; empresas que dejan de reportar; cruces por NIT (solo el 49 % de los procesos tiene NIIF).
  - **Calidad:** fuga de información por fecha de publicación; heterogeneidad entre sectores; desbalance de clases.
  - **Entregables:** que la mejora no se traduzca en pérdida evitada; meta de M1 inestable.
  - **Tiempo y gente:** ocho semanas y dependencia de un modelador.
  - **Contrato y legal:** licencias de datos; empresas identificadas.
- **Su AMEF:** los RPN más altos serían fuga de información, sesgo de supervivencia y beneficio no demostrado. Acciones: usar la fecha de radicación de los estados financieros como fecha de alerta, archivar cortes mensuales, retroprueba con origen móvil y protocolo de modo sombra.

**Opción B. Opción A más una capa sectorial y territorial para límites de concentración.**
- **Qué es:** además del puntaje por empresa, un índice de estrés por sector (CIIU) y por región para fijar límites y apetito de riesgo. Usa los siniestros del FNG por CIIU, la cartera comercial por municipio de la Superfinanciera, el PIB departamental y las licencias. La EBA y Basilea piden límites por sector y geografía.
- **Riesgos que agrega:** datos agregados que no se pueden ligar a una empresa; series cortas o con quiebres (el FNG de 2025 parece incompleto); falsa causalidad.
- **En la AMEF:** sube el riesgo de alcance (dos productos en ocho semanas). Acción: dejar la capa sectorial como entregable secundario.

**Opción C. Mantener vivienda (constructoras e inmobiliarias), corrigiendo los comentarios.**
- **Qué es:** el mismo proyecto de la Guía 2, con más rigor.
- **Ventaja:** continuidad y foco sectorial (choque de Mi Casa Ya).
- **Desventaja:** solo 169 a 386 eventos.
- **En la AMEF:** "pocos eventos" queda con RPN muy alto. Acciones: ampliar a CIIU 41-43 y 68, usar modelos regularizados y reportar intervalos.
- **Sirve como subcaso de la Opción A:** el modelo de todas las industrias, evaluado en construcción.

**Opción D. Pymes con garantía del FNG (riesgo de siniestralidad por sector y territorio).**
- **Qué es:** pronosticar la siniestralidad de créditos garantizados por sector y municipio, para fijar precio o cupo de garantías. Datos públicos 2010-2026.
- **Desventaja:** los datos son agregados (no hay empresa), así que el modelo supervisado sería de series o panel agregado y con menos poder.
- **Su RBS:** riesgos de granularidad y de cambios de política del FNG.
- **Veredicto:** más débil que A.

**Opción E. Riesgo hipotecario territorial** (estudiada en la Guía 2): era extensión futura; no se recomienda como núcleo.

**Recomendación para la reunión:** Opción A, con C como caso de estudio dentro de ella (construcción) y B como extensión si sobra tiempo. Así se responden los cuatro comentarios con evidencia y la Guía 3 queda muy coherente: los comentarios del evaluador se convierten en los riesgos de mayor RPN, con acciones concretas.

## 6. Datos que se descargaron (hoy en `datos/`; los de vivienda quedaron fuera del repositorio)
- **Fuentes completas en CSV:**
  - 10.000 empresas más grandes;
  - sujetos obligados de Supersociedades;
  - cartera por municipio de la Superfinanciera;
  - siniestros del FNG (municipio, CIIU, departamento, movilización);
  - subsidios de Minvivienda;
  - licencias, actos registrales, actos notariales y escrituras de la SNR.
- **Estados financieros NIIF de todas las empresas, 2015-2025:** balance y resultados con conceptos clave.
- **Ya copiados:** carátula, insolvencia, UNGRD, IGAC procesado y panel de constructoras.
- **Microanálisis:** quedó en `datos/LEEME_DATOS.md`.

## 7. Información más frecuente que la anual: qué es público y confiable
Restricción del proyecto: solo información pública y verificable. Los datos internos de un banco (comportamiento de pago, uso de cupos, saldos en cuentas, centrales de riesgo, estados intermedios que exige el contrato de crédito) son las señales mensuales más fuertes según la literatura (Elul et al., 2010; Machado et al., 2025), pero no son públicos. Quedan como **limitación declarada y trabajo futuro**: el kit de réplica explica cómo agregarlos.

| Fuente pública | Frecuencia y alcance | Qué aporta | Verificado |
|---|---|---|---|
| Estados financieros NIIF (Supersociedades) | Anual; ~28.000 empresas | Puntaje estructural (núcleo del modelo) | Sí: AUC 0,83 en origen móvil |
| Base de insolvencia (Supersociedades) | Corte mensual | Actualiza la variable objetivo y el seguimiento de la lista | Sí (solo procesos vigentes; archivar cada corte) |
| SECOP II, contratos (jbjy-vk9h), suspensiones (u99c-7mfm), multas SECOP I (4n4q-k399) | Diaria, por NIT y fecha | Señal mensual para empresas que contratan con el Estado (contratistas y constructoras) | Parcial: el 19 % de las empresas con evento y el 14 % de una muestra sin evento firmaron contratos desde 2017. Entre las que contratan, los contratos bajan de 3,35 a 2,83 en promedio el año previo al evento (señal débil y descriptiva) |
| RUES (estado y renovación de la matrícula) | Mensual | Disparador de monitoreo (no renovar, cambio de estado) | Solo foto actual, sin historia: no permite retroprueba |
| Señales sectoriales: siniestros del FNG por CIIU, cartera comercial por municipio, DANE | Mensual a trimestral | Ajuste por ciclo y sector | Datos agregados (no por empresa) |

**Propuesta:** arquitectura en dos capas.
1. **Capa anual:** el puntaje con los estados financieros, que se valida en la tesis.
2. **Capa de disparadores públicos más frecuentes:** SECOP, RUES y la base de insolvencia mensual para las empresas cubiertas, que se evalúa como hipótesis secundaria con la misma regla de origen móvil.

**Para la RBS y la AMEF:**
- **Riesgo "desfase de la información anual"** (la alerta llega tarde porque los estados se radican al año siguiente). Severidad y detección altas. Acciones: alinear la alerta con la fecha de radicación, usar disparadores públicos más frecuentes y declarar los datos internos como mejora en el piloto.
- **Riesgo "cobertura parcial de SECOP"** (solo cerca del 19 %). Se mitiga usándolo como señal adicional y no como requisito.
