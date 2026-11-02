# Entrega de la Guía 1: calificación 90 % (90 / 100 puntos)

Tarea en equipo calificable (Grupo 26, 4 miembros). Fecha límite: 18 de octubre de 2026, 23:59 (Colombia). Enviada el 18 de octubre a las 23:35.
Calificación más reciente y más alta: 90 %. Comentarios guardados el 24 de octubre de 2026.

Entregable enviado: un archivo ZIP con `Entrega_projectCharter.pdf` y `Entrega_Guia1.pdf` (335 KB). En `entregas/guia1/` están los PDF exportados de los archivos finales.

## Cómo te calificaron

| Rúbrica | Criterio | Peso | Puntos | Nivel que corresponde a ese puntaje |
|---|---|---|---|---|
| 1 | Completitud del formato | 10 | 10 | Sobresaliente |
| 2 | Necesidades de la compañía: contexto y planteamiento del problema | 40 | 36 | Alto |
| 3 | Métricas: definición de criterios de éxito | 15 | 14 | Alto |
| 4 | Métricas: identificación de criterios en el desempeño del proyecto (negocio y de proceso) | 10 | 7 | Medio |
| 5 | Identificación de recursos y limitantes | 15 | 14 | Alto |
| 6 | Planificación inicial de actividades | 10 | 9 | Alto |
| **Total** | | **100** | **90** | |

Los niveles se deducen de los puntos, porque Coursera muestra los cuatro niveles de cada rúbrica y solo da el puntaje obtenido. Los criterios de cada nivel son los de la rúbrica de la Guía 1 (`GUIA1_v5.pdf`, en Coursera, semana 1).

## Retroalimentación del evaluador (texto completo)

Hicieron un buen trabajo al estructurar la propuesta y plantear una solución orientada a apoyar el análisis del riesgo en el segmento de crédito constructor. Sin embargo, hay algunos aspectos que deben fortalecer para lograr una mayor coherencia entre el problema de negocio, la disponibilidad de información y la planeación del proyecto.

En primer lugar, es importante validar si las fuentes de datos identificadas son suficientes para desarrollar los análisis que proponen. En particular, deberían considerar la integración de fuentes adicionales que permitan delimitar y caracterizar las zonas de interés. En la Parte III, pregunta 2, plantean estimar el valor por zona y tipo de inmueble; sin embargo, la propia tabla de fuentes indica que el registro disponible no contiene características específicas del inmueble, sino únicamente la clasificación urbana/rural. Esta limitación debe resolverse mediante la identificación de fuentes complementarias o, si no es posible acceder a ellas, mediante un ajuste del alcance de la solución. Asimismo, una vez definan la unidad territorial de análisis y los territorios que incluirán en el proyecto, deben revisar y ajustar la formulación del problema de negocio para que sea consistente con la información disponible y el alcance real de la propuesta.

En segundo lugar, deben fortalecer la definición de las métricas y sus líneas base. Actualmente, dos métricas tienen como valor actual "Por levantar con el banco" y otra presenta "Meta por acordar" como objetivo. Estos elementos siguen pendientes y deben revisarse para establecer cómo se medirán los resultados y cuáles serán los criterios de éxito. También es necesario definir un umbral para las alertas que generará la solución y mantener una única definición del error a lo largo del documento (media o mediana), justificando la elección según el propósito del análisis y las características de los datos.

Adicionalmente, aunque el banco se plantea como escenario de referencia, en el contexto presentado no incluyen cifras que permitan dimensionar la relevancia de la problemática en el segmento de crédito constructor. Les recomiendo incorporar al menos una cifra pública sobre este segmento en Colombia, por ejemplo, del DANE o la Superintendencia Financiera, que permita contextualizar su magnitud y sustentar la importancia del problema de negocio. Deben distinguir entre la información pública utilizada para justificar el contexto y los datos específicos del banco.

Finalmente, el cronograma requiere mayor nivel de detalle. Las etapas de DMAIC son categorías generales de referencia, pero no sustituyen la descripción de las actividades concretas que desarrollarán en cada fase. Incluyan las actividades asociadas a la elaboración de las guías previstas en el programa del curso y establezcan fechas calendario, en lugar de indicar únicamente semanas. Además, incorporen los principales entregables por fase, los hitos de revisión y la relación entre la planificación y las restricciones identificadas; por ejemplo, pueden contemplar semanas de holgura para incorporar correcciones. Tengan presente que, para la entrega final del anteproyecto, deben seleccionar y justificar las técnicas y los modelos que utilizarán, pero su implementación no debe programarse como parte de las ocho semanas de trabajo de este curso.

El principal reto entonces es asegurar que la solución propuesta sea viable con las fuentes de información disponibles y que su alcance, sus métricas y su planificación sean consistentes entre sí. La definición de la unidad territorial, la validación de las variables requeridas y el cierre de las métricas pendientes son aspectos prioritarios para sustentar la viabilidad y el valor de negocio de la propuesta.

## Resumen de lo que hay que corregir (para la Guía 2 y el anteproyecto)

1. **Fuentes y alcance:** el registro del IGAC no trae características del inmueble (solo urbano/rural), así que "valor por zona y tipo de inmueble" necesita fuentes complementarias o un alcance más modesto.
2. **Unidad territorial:** definir qué territorios entran y ajustar el planteamiento del problema de negocio a ese alcance.
3. **Métricas:** cerrar las líneas base ("por levantar con el banco") y las metas ("por acordar"); definir un umbral para las alertas; usar una sola definición de error (media o mediana) en todo el documento y justificarla.
4. **Contexto:** al menos una cifra pública del segmento de crédito constructor en Colombia (DANE o Superintendencia Financiera), distinguiendo información pública de datos del banco.
5. **Cronograma:** actividades concretas por fase (no solo las etapas DMAIC), actividades de las guías del curso, fechas calendario, entregables por fase, hitos de revisión, semanas de holgura; y no programar la implementación de los modelos dentro de las 8 semanas del curso: solo seleccionarlos y justificarlos.
