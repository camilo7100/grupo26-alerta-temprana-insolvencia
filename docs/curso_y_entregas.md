# Curso, guías y entregas

Curso: *Gerencia de Proyectos de Analytics* (MIAD, Uniandes), en Coursera, 8 semanas (del 5 de octubre al 29 de
noviembre de 2026). Todas las guías alimentan el **anteproyecto**, que es el documento final. Los enunciados completos,
las rúbricas y los formatos están en Coursera; aquí va lo necesario para trabajar.

## Calendario de entregas en equipo
| Entrega | Vence (hora de Colombia) | Calificación |
|---|---|---|
| Guía 1: carta del proyecto (CAP) y problema de negocio | 18 oct, 23:59 | **90 %** |
| Guía 2: planteamiento del problema de analytics | 25 oct, 23:59 | **94 %** |
| Guía 3: RBS y AMEF | 1 nov, 23:59 | **95 %** |
| Video de avance del anteproyecto | 1 nov, 23:59 | **91,25 %** |
| Coevaluación (individual) | 8 nov, 23:59 | 100 % |
| Guía 4: preprocesamiento de datos (máx. 10 páginas) | 15 nov, 23:59 | **100 %** |
| Anteproyecto (documento final, 40 % del proyecto; incluye el contenido de la Guía 5) | 25 nov, 23:59 | **100 %** |
| Video final del anteproyecto | 26 nov, 23:59 | **95,50 %** |
| Coevaluación final (individual) | 29 nov, 23:59 | 100 % |

La Guía 5 (cierre y monitoreo) no se entrega aparte: su contenido va dentro del anteproyecto. Los cuestionarios son
individuales y no se registran aquí.

## Guía 3: RBS y AMEF
- **Entregable:** PDF con la RBS y la AMEF del proyecto (formato del curso: `Guia-3-Formatos.xlsx`, en la sección Recursos).
- **Parte I, RBS:** riesgos en tres niveles.
  - **Nivel 1:** factores como tiempo, gente, costos, entregables, calidad, contrato y datos.
  - **Nivel 2:** tipo de riesgo.
  - **Nivel 3:** riesgo concreto del proyecto.
- **Parte II, AMEF:** por cada riesgo de nivel 3 se registran:
  - modo de falla (requerimiento y fase);
  - efectos;
  - severidad (1-10);
  - causa;
  - ocurrencia (1-10);
  - controles actuales;
  - detección (1-10);
  - RPN = severidad × ocurrencia × detección;
  - acciones, responsables y plazos para los RPN altos.
- **Rúbrica:**
  - **Despliegue de riesgos (50 %):** niveles coherentes con el proyecto y entre sí.
  - **Ponderación (50 %):** dos metodologías coherentes (por ejemplo, AMEF y matriz de probabilidad e impacto),
    clasificación por RPN y acciones realizables.
- **Insumo:** `docs/riesgos.md` (registro completo y plan de respuesta) y `docs/proyecto.md`, sección 6.

## Guía 4: preprocesamiento de datos
- **Parte I, calidad:** fuentes y granularidad; dimensiones de valor del dato (fidelidad, integridad, accesibilidad,
  edad); totalidad, consistencia, claridad y formato.
- **Parte II, limpieza:** técnicas de limpieza y entendimiento de los datos aplicadas al problema.
- **Extensión:** máximo 10 páginas.
- **Insumo:** `docs/proyecto.md`, sección 9, y `datos/LEEME_DATOS.md`.
- **Materia prima (15 nov):** `docs/guia4/LEEME_GUIA4.md` dice de dónde sale cada parte del informe (tablas de calidad y
  limpieza de Diana en Drive; tablas `t01`–`t12` y figuras `f01`–`f05` del cuaderno de entendimiento).

## Retroalimentación recibida (texto completo en `retroalimentacion/`)
**Guía 1 (90 %):**
- validar que las fuentes alcanzan para el análisis propuesto;
- cerrar líneas base y metas de las métricas, con un umbral de alerta;
- dar al menos una cifra pública del tamaño del segmento;
- cronograma con actividades concretas, fechas calendario, entregables por fase, hitos y holguras;
- no programar la implementación de modelos dentro de las 8 semanas.

**Guía 2 (94 %: 54/60, 30/30, 10/10):**
1. validar cuántas empresas tienen información y cuántos eventos hay por año;
2. evitar la fuga de información;
3. explicar qué decisión dispara cada alerta y con qué indicadores se mide la mejora;
4. recalcular la meta de M1 con origen móvil completo.

**Guía 3 (95 %: despliegue 50/50, ponderación 45/50):**
1. presentar la ampliación (de constructoras e inmobiliarias a la cadena y a todas las industrias) como un cambio de
   alcance explícito, coherente con el riesgo 7.2.1;
2. separar lo que se atiende en el curso de lo que es de etapas posteriores (validación bancaria 8.1.1, piloto en modo
   sombra dentro de 3.1.1) y declararlo como limitación;
3. revisar la detección de 1.2.3 y 1.2.4: sin controles, la escala pide 9-10, o describir qué detecta la falla.

**Video de avance (91,25 %: estructura 10/10, información 35/35, apoyos visuales 14/20, calidad 9/10, duración 5/5):**
esquema que conecte problema, datos, técnicas y métricas; íconos y gráficas en la sección de datos; sin referencias a las
guías; audio nivelado; profundizar el entendimiento de los datos en la Guía 4.

**Guía 4 (100 %: calidad 10/10, limpieza 45/45, entendimiento 35/35):**
1. separar claridad y formato en la Tabla 1, cada una con su evaluación y conclusión;
2. dejar una sola cifra de valores recortados por cola (el informe dice 603 y 636);
3. calcular los percentiles de recorte y las medianas de imputación solo con los años de entrenamiento de cada ventana del
   origen móvil y aplicarlos a los de prueba (hoy se calculan sobre todo el panel: fuga de información);
4. incluir en los anexos las tablas de calidad y de limpieza del cuaderno.

**Anteproyecto (100 %: 104/104, todo en Sobresaliente).** Ajustes para Proyecto Aplicado:
1. no imputar con la mediana la cobertura de intereses de las empresas sin deuda (su cobertura sería alta); darles un
   tratamiento propio, por ejemplo una variable indicadora "sin deuda";
2. agregar a la Tabla 16 de aceptación el criterio de pendiente de calibración, decir cómo se verifica después de
   recalibrar y fijar la regla para pasar a la regresión logística si el modelo candidato no lo cumple.

**Video final (95,50 %: estructura 10/10, claridad 20/20, enfoque y método 30/30, apoyos visuales 20/20, calidad 10,5/15,
duración 5/5):** cambios de volumen y ruidos ocasionales en el audio, como en el video de avance.

Guía 2: para llegar a "Sobresaliente" faltó explicar de forma completa cómo los resultados apoyan la pregunta de negocio y
describir los recursos con detalle.

**Cómo se responde cada comentario:** `docs/proyecto.md`, secciones 2 a 5.
