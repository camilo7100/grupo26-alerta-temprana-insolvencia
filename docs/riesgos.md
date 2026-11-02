# Registro de riesgos (Guía 3: RBS y AMEF)

Actualizado el 1 de noviembre de 2026. Es la versión de trabajo del registro que va en la Guía 3 (el Word se edita en Drive). Al cambiar una valoración se corrige aquí y se anota en `CAMBIOS.md`.

## Método
- **RBS:** tres niveles orientados a la fuente del riesgo (Hillson, 2002). El nivel 1 adapta los factores de la guía y agrega el entorno.
- **AMEF:** severidad y detección con las escalas del curso; ocurrencia adaptada al horizonte del proyecto (1-2: menos de 5 %; 3-4: 5-20 %;
  5-6: 20-50 %; 7-8: 50-80 %; 9-10: más de 80 % o ya observado).
  - RPN = Sev × Oc × Det;
  - alto: 500 o más; medio: 125-499; bajo: 10-124.
- **Segunda metodología:** registro de riesgos del curso (probabilidad × impacto), con el impacto en horas de retrabajo a $60.000 la hora.
  - Spearman con el RPN: 0.9;
  - los cinco primeros son iguales en ambas;
  - exposición esperada: 304.9 h sin tratamiento y 188.5 h con el plan (presupuesto: 320 h).

## Registro (ordenado por RPN)

| ID | Nivel 1 / nivel 2 | Riesgo y evidencia | Sev | Oc | Det | RPN | Nivel | Acción | Responsable y plazo |
|---|---|---|---|---|---|---|---|---|---|
| 3.1.1 | Entregables / Valor de negocio | La mejor detección no se traduce en pérdida evitada: la ventaja en deuda en riesgo es de 54 % frente a 50 % (comentario 3 del evaluador). | 9 | 8 | 8 | 576 | Alto | Retroprueba frente a la regla actual y el Z″ de Altman; escenarios de pérdida evitada (pérdida dado el incumplimiento de 30 % a 60 %, mitigación de 10 % a 30 %; Stein, 2005; Blöchlinger y Leippold, 2006); diseño de modo sombra y piloto campeón-retador; validación con 3 a 5 profesionales de riesgo. | Diana Marcela y Pablo; 25-nov-2026 |
| 1.1.2 | Datos / Definición de la variable objetivo | Sesgo de supervivencia: la base solo publica procesos vigentes; el 14,5 % de los procesos de julio de 2024 ya no está en julio de 2026 y las aperturas de 2023 pasan de 1.036 a 637 (−39 %). | 8 | 10 | 7 | 560 | Alto | Unir los 27 cortes publicados (julio de 2024 a octubre de 2026) y archivar cada corte nuevo; sensibilidad entrenando con 2021-2024; derecho de petición a Supersociedades por el histórico de terminados (Ley 1755 de 2015). | Miguel Ángel; 15-nov-2026 |
| 1.1.1 | Datos / Definición de la variable objetivo | Etiqueta tardía: en las reorganizaciones en ejecución (56 % de la base) el "año de apertura" es el del acuerdo, en promedio 1,3 años después de la admisión; el 62 % de los eventos del panel (949 de 1.531) ya estaba admitido en el año de sus estados. | 9 | 10 | 6 | 540 | Alto | Etiqueta con la fecha del auto de admisión y exclusión de los estados del año de admisión en adelante, con prueba automática. Ya se probó: 1.059 eventos, AUC 0,85 y 56 % de eventos en el 10 % revisado. | Miguel Ángel (datos) y Camilo Ruiz (validación); 15-nov-2026 |
| 2.1.1 | Calidad / Validez de la evaluación | Fuga de información por fecha: usar la fecha de corte (31 de diciembre) como fecha de disponibilidad de las variables. | 9 | 8 | 7 | 504 | Alto | Fecha de disponibilidad = fecha de radicación (prefijo t+1 del radicado); prueba automática; origen móvil sobre la fecha de alerta. | Camilo Ruiz; 15-nov-2026 |
| 5.1.1 | Gente / Perfiles y disponibilidad | Concentración de la modelación en una sola persona (Tabla 5 de la Guía 2). | 8 | 5 | 7 | 280 | Medio | Repositorio con instructivo reproducible (17 minutos, verificado), trabajo en pareja con el ingeniero de datos y revisión cruzada de cada cambio. | Diana Marcela; desde 2-nov-2026 |
| 1.2.2 | Datos / Cobertura y cruce de fuentes | Empresas que dejan de reportar antes del evento (requerimiento D1). | 6 | 7 | 6 | 252 | Medio | Variable "sin reporte reciente" con el último estado disponible; medir eventos sin NIIF previo. | Miguel Ángel; semana 2 del desarrollo |
| 2.2.2 | Calidad / Desempeño y robustez | Cambio de régimen: los Decretos 560 y 772 de 2020 y el ciclo económico; los eventos pasan de 84 (2018) a 256 (2020). | 7 | 7 | 5 | 245 | Medio | PSI anual, prueba de estrés 2020 y 2024-2026, variable de régimen y reentrenamiento anual. | Camilo Ruiz; semana 6 |
| 2.2.1 | Calidad / Desempeño y robustez | Desbalance de clases: la prevalencia anual va de 0,4 % a 1,0 % del universo. | 6 | 8 | 5 | 240 | Medio | Calibración (Platt o isotónica) y Brier por año; umbral por capacidad de revisión. | Camilo Ruiz; semana 6 |
| 2.1.2 | Calidad / Validez de la evaluación | Inestabilidad entre años: la deuda en riesgo anticipada va de 17 % a 75 % según el año y en 2022 gana la regla de apalancamiento. | 7 | 8 | 4 | 224 | Medio | Fijar M1 con el promedio y el rango del origen móvil e intervalos por remuestreo; reportar eventos y deuda por separado. | Camilo Ruiz; 25-nov-2026 |
| 1.3.2 | Datos / Disponibilidad y formato | Desfase de la información anual: los estados del año t se radican en t+1 (los de 2025 se publicaron en julio de 2026). | 7 | 10 | 3 | 210 | Medio | Medir la anticipación desde la radicación; disparadores mensuales públicos (insolvencia, SECOP II). | Camilo Ruiz; semana 6 |
| 2.2.3 | Calidad / Desempeño y robustez | Heterogeneidad sectorial: las razones financieras no son comparables entre industrias (la construcción tiene apalancamiento estructural alto). | 5 | 7 | 6 | 210 | Medio | Desempeño por macrosector y razones relativas al sector (percentil por CIIU). | Pablo y Camilo Ruiz; semana 5 |
| 7.2.1 | Contrato y legal / Alcance | Alcance creciente: capa sectorial, SECOP II, contexto de vivienda. | 6 | 7 | 5 | 210 | Medio | Congelar el núcleo (requerimientos de 56 puntos o más); extensiones solo con holgura; registro en CAMBIOS.md. | Diana Marcela; 8-nov-2026 |
| 3.2.1 | Entregables / Adopción por el usuario | Opacidad del puntaje: alertas sin una explicación que el comité entienda (B1, R2). | 7 | 5 | 6 | 210 | Medio | Ficha con los tres factores de cada alerta (coeficientes y SHAP); prueba de utilidad con usuarios. | Pablo; semana 7 |
| 4.1.1 | Tiempo / Retrasos | Las correcciones de datos (etiqueta, cortes, fechas) superan las 16 h de holgura del plan. | 6 | 7 | 5 | 210 | Medio | Adelantar al anteproyecto los prototipos de corrección (la etiqueta ya está prototipada); seguimiento semanal de horas. | Diana Marcela; semanal |
| 1.3.1 | Datos / Disponibilidad y formato | Cambios de formato: tildes dañadas en el portal, otros nombres de concepto en 2015-2016 y el corte de octubre de 2026 pasó de 15 a 19 columnas. | 6 | 8 | 4 | 192 | Medio | Validación automática de conteos y columnas contra el instructivo; lectura de columnas por nombre. | Miguel Ángel; semana 1 |
| 8.1.1 | Entorno / Regulación y uso bancario | El modelo público no cumple por sí solo la validación que exige un banco (SARC, NIIF 9, SR 11-7) sin datos internos. | 7 | 9 | 3 | 189 | Medio | Documentación de validación y kit de réplica con datos internos. | Pablo; 25-nov-2026 |
| 1.2.1 | Datos / Cobertura y cruce de fuentes | Cruce parcial: solo 1.802 de 5.249 procesos (34 %) tienen estados NIIF del año previo; las empresas pequeñas no reportan. | 6 | 10 | 3 | 180 | Medio | Redefinir B2 como cobertura de quienes reportan y declarar el alcance; kit de réplica para datos internos. | Pablo; 25-nov-2026 |
| 5.1.2 | Gente / Perfiles y disponibilidad | Disponibilidad irregular: 10 h por semana por persona, en paralelo con el trabajo. | 5 | 6 | 4 | 120 | Bajo | Reunión semanal de 30 minutos. | Diana Marcela |
| 3.2.2 | Entregables / Adopción por el usuario | Exceso de alertas: más de 40 alertas por evento genera rechazo (R1). Con la etiqueta corregida son unas 25 por evento detectado (2024). | 6 | 5 | 3 | 90 | Bajo | Monitorear en cada reentrenamiento. | Camilo Ruiz |
| 4.1.2 | Tiempo / Retrasos | Choque con otras entregas del curso (Guía 4 el 15 de noviembre, anteproyecto el 25 de noviembre). | 5 | 6 | 3 | 90 | Bajo | Monitorear. | Diana Marcela |
| 7.1.1 | Contrato y legal / Licencias y datos | Incumplir la licencia CC BY-SA 4.0 o exponer datos personales (comerciantes personas naturales, correos de notificación; Ley 1581 de 2012). | 7 | 3 | 4 | 84 | Bajo | Atribución en cada tabla y figura; sin NIT en los entregables. | Pablo |
| 6.1.2 | Costos y tecnología / Herramientas | Cortes o límites de la API de datos.gov.co en consultas largas. | 4 | 6 | 3 | 72 | Bajo | Monitorear. | Miguel Ángel |
| 6.1.1 | Costos y tecnología / Herramientas | Resultados no reproducibles entre equipos (versiones de librerías). | 6 | 3 | 2 | 36 | Bajo | Fijar versiones de librerías. | Miguel Ángel |

## Plan de respuesta (RPN altos y medios más altos)

Suma 64 horas:
- 44 h reemplazan trabajo ya planeado en las semanas 1, 2 y 6;
- 16 h corresponden al anteproyecto;
- 4 h salen de la holgura.

| ID | Acción | Horas | Indicador de cierre | RPN residual (Sev×Oc×Det) |
|---|---|---|---|---|
| 3.1.1 | Retroprueba, escenarios de pérdida evitada y diseño de modo sombra y piloto; entrevistas de Kano. | 16 | Capítulo de valor con pérdida evitada por escenario y protocolo de piloto aprobado por el equipo | 9×5×4 = 180 |
| 1.1.2 | Unir los 27 cortes, archivar los nuevos y medir la sensibilidad del modelo. | 10 | Procesos recuperados y diferencia de AUC con y sin ellos | 8×7×3 = 168 |
| 1.1.1 | Etiqueta con fecha del auto de admisión y prueba automática. | 8 | 0 estados con fecha igual o posterior a la admisión | 9×3×2 = 54 |
| 2.1.1 | Fecha de radicación como fecha de disponibilidad y prueba automática. | 6 | 0 variables posteriores a la fecha de alerta | 9×3×2 = 54 |
| 5.1.1 | Trabajo en pareja y revisión cruzada en el repositorio. | 4 | Otro integrante reproduce el modelo sin ayuda | 8×3×3 = 72 |
| 1.2.2 | Variable de ausencia de reporte y conteo de eventos sin NIIF previo. | 6 | Eventos sin NIIF previo medidos y modelados | 6×7×3 = 126 |
| 2.2.2 | PSI anual y prueba de estrés 2020 y 2024-2026. | 8 | PSI menor a 0,25 o reentrenamiento documentado | 7×6×3 = 126 |
| 2.2.1 | Calibración y Brier por año; umbral por capacidad. | 6 | Pendiente de calibración entre 0,8 y 1,2 | 6×5×3 = 90 |
