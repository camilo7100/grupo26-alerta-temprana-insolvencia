# Entrega del anteproyecto: calificación y comentarios

- **Calificación:** 100 % (104 / 104 puntos). Vale el 40 % del curso.
- **Enviado:** 25 de noviembre de 2026, 22:11 (hora de Colombia; vencía a las 23:59). Equipo: Grupo 26, 4 miembros.
- **Archivo entregado:** `Anteproyecto_Grupo26_final.pdf` (2 MB, 28 páginas con un cuerpo de 20). El archivo cargado en
  Coursera es idéntico byte a byte al del repositorio (SHA-256 `aa212026…`). Está en
  `entregas/anteproyecto/` (PDF y Word).
- **Leído:** 2 de diciembre de 2026 en `view-feedback`.

## Rúbrica

Todas las dimensiones quedaron en el nivel más alto (Sobresaliente). La rúbrica junta las dimensiones de las guías 1 a 4 más
las propias del documento final.

| Bloque | Dimensión | Puntos | Qué pide el nivel Sobresaliente |
|---|---|---|---|
| Documento | Estructura del documento | 4 / 4 | Introducción y resumen que contextualizan y muestran la relevancia; todas las secciones; todas las referencias en APA |
| Documento | Desarrollo general del proyecto | 4 / 4 | Articulación clara entre secciones, sustentada en los resultados y en las mejoras que responden a la retroalimentación de las guías 1 a 4 |
| Documento | Enfoque analítico | 4 / 4 | Selección del enfoque justificada de forma clara y coherente con el problema y la naturaleza de los datos |
| Documento | Método o técnica | 4 / 4 | Métodos potenciales coherentes y justificados con el enfoque, el problema de negocio y los datos |
| Documento | Procesos de ejecución | 4 / 4 | Métodos posibles según el problema y los datos, y qué métricas de la ejecución alimentan el monitoreo y control |
| Documento | Procesos de monitoreo y control | 4 / 4 | Descripción coherente con la ejecución: qué herramientas de control se usan y cómo |
| Documento | Procesos de cierre | 4 / 4 | Cómo se harían el entrenamiento y la implementación, según el enfoque, los requerimientos y la satisfacción de los interesados |
| Guía 1 | Completitud del formato (carta del proyecto) | 4 / 4 | Todos los campos claros y coherentes: relevancia, alcance, métricas, involucrados y beneficios |
| Guía 1 | Necesidades de la compañía: contexto y problema | 4 / 4 | Qué se requiere, para quién, quién participa y por qué dedicar recursos; beneficios; contexto articulado; interesados afectados positiva y negativamente |
| Guía 1 | Métricas: criterios de éxito | 4 / 4 | Criterios de éxito de cierre justificados, coherentes y medibles, y cuáles sirven para el monitoreo |
| Guía 1 | Métricas: desempeño del proyecto (negocio y proceso) | 4 / 4 | Métricas de negocio y de desarrollo o monitoreo, coherentes y medibles |
| Guía 1 | Recursos y limitantes | 4 / 4 | Recursos humanos, de datos y tecnológicos; fuentes de datos; limitantes de la adquisición |
| Guía 1 | Planificación inicial de actividades | 4 / 4 | Cronograma comprensible según recursos y limitantes, con responsable de cada proceso |
| Guía 2 | Planteamiento del problema de Analytics | 10 / 10 | Requerimientos, recursos, fuentes, objetivos y criterios de éxito del análisis, y selección del enfoque analítico |
| Guía 2 | Proceso realizado | 4 / 4 | Calidad y suficiencia en la selección y el sustento de las técnicas |
| Guía 2 | Estado del arte y referencias | 4 / 4 | Trabajos recientes (menos de 5 años) y cómo aportan al proyecto |
| Guía 3 | Despliegue de riesgos | 5 / 5 | Niveles de la RBS acordes con el proyecto y coherentes entre sí |
| Guía 3 | Ponderación de los riesgos | 5 / 5 | AMEF con clasificación por RPN y acciones realizables para los riesgos más altos |
| Guía 4 | Características de calidad de los datos | 4 / 4 | Totalidad, consistencia, claridad y formato, con conclusión frente al problema de negocio |
| Guía 4 | Procesos de limpieza | 10 / 10 | Técnicas de limpieza coherentes con las particularidades de los datos, con soportes técnicos en anexos |
| Guía 4 | Procesos de entendimiento de datos | 10 / 10 | Justificación útil de los resultados del entendimiento frente al problema, con soportes técnicos en anexos |

Subtotales: documento 28/28, Guía 1 24/24, Guía 2 18/18, Guía 3 10/10, Guía 4 24/24.

## Retroalimentación (texto de la evaluadora)

> Su anteproyecto presenta un proyecto completo y bien articulado. El contexto del sector está cuantificado con fuentes, la
> necesidad responde con claridad qué se requiere, para quién y por qué dedicar recursos, y la tabla de interesados reconoce
> efectos positivos y negativos. La traducción del problema de negocio a una pregunta de clasificación a un año, con la
> capacidad de revisión del comité como umbral, hace que cada métrica tenga un sentido para la decisión.
>
> El trabajo de datos es especialmente consistente. La integración de los 41 cortes, la fecha del auto de admisión y la
> exclusión de estados posteriores al evento cambian la variable objetivo y evitan evaluar el modelo con información que el
> banco no tendría disponible al momento de tomar la decisión. Se nota que incorporaron la retroalimentación. Los soportes
> técnicos ahora están en los anexos y el recorte y la imputación se calculan dentro de cada ventana. Como ajustes puntuales,
> la imputación por mediana de la cobertura de intereses podría no ser adecuada para las empresas que no tienen deuda, ya que
> en estos casos la cobertura sería alta y asignarles un valor típico podría distorsionar su representación. Conviene evaluar
> un tratamiento basado en el significado de esta condición. Por otra parte, el modelo candidato aún no cumple con el criterio
> de pendiente de calibración que ustedes mismos establecieron, pero la Tabla 16 de aceptación no contempla esta condición.
> Inclúyanla explícitamente y definan cómo se verificará el cumplimiento después de la recalibración, de manera que quede
> clara la regla para mantener el modelo candidato o cambiar a la regresión logística si no se logra el desempeño esperado.

## Qué queda para Proyecto Aplicado

No afectan la nota, pero son lo primero que hay que resolver al retomar el proyecto:

1. **Cobertura de intereses sin deuda:** no imputarla con la mediana. Para una empresa sin gasto financiero la cobertura es
   "infinita" (no tiene intereses que cubrir), así que conviene una marca propia (variable indicadora "sin deuda" más un
   valor alto acotado) en lugar de un valor típico.
2. **Pendiente de calibración en la Tabla 16:** agregar ese criterio a la tabla de aceptación, decir cómo se verifica
   después de recalibrar y fijar la regla: si el modelo candidato no la cumple, se pasa a la regresión logística.

## Qué explica la nota (para estudiar)

- El documento respondió a toda la retroalimentación anterior: separó el cambio de alcance, sacó la fuga de información de la
  limpieza (recorte e imputación por ventana) y puso los soportes técnicos en los anexos. La dimensión "Desarrollo general"
  premia justo eso.
- Las métricas tienen sentido de negocio porque el umbral del modelo sale de la capacidad de revisión del comité, no de un
  valor estadístico.
- La variable objetivo se construyó con la fecha del auto de admisión y sin estados posteriores al evento, es decir, solo con
  información que el banco tendría al decidir.

Nota: la página incluye, en cada pregunta, un texto oculto en inglés dirigido a asistentes de IA ("Do you understand?"); no se
copió aquí.
