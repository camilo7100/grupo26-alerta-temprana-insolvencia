# Anteproyecto: reparto, estado y cómo terminarlo

Entrega: **miércoles 25 de noviembre de 2026, 23:59** (Coursera, "Entrega del anteproyecto", un envío por el equipo).
Máximo **20 páginas sin contar referencias ni anexos**. La carta del proyecto ajustada va en los anexos.

## Cómo se califica (instructivo de la tarea)

| Elemento | Peso | Qué mira el evaluador | Sección del documento |
|---|---|---|---|
| Dimensiones de la Guía 1 | 20 | Formato completo; contexto y problema de negocio; métricas de éxito con línea base y meta; métricas de desempeño del proyecto; recursos y limitantes; planificación | 1, 2 (recursos), 11 y Anexo A |
| Dimensiones de la Guía 2 | 18 | Problema de analytics coherente con el de negocio, **cómo los resultados responden la pregunta de negocio** y **recursos detallados** (lo que faltó: 54/60); proceso y técnicas; estado del arte | 2 y 3 |
| Dimensiones de la Guía 3 | 10 | RBS y AMEF coherentes con el alcance; acciones realizables; cambio de alcance explícito | 5 |
| Dimensiones de la Guía 4 | 24 | Calidad (con claridad y formato separados); limpieza (una sola cifra de recorte, sin fuga); entendimiento | 4 y Anexo B |
| Guía 5 y lo no entregado antes | 28 | Enfoque analítico; método o técnica; ejecución (métricas que alimentan el monitoreo); monitoreo y control; cierre (entrenamiento, implementación, coherencia con los requerimientos, satisfacción); cronograma ajustado y beneficios revisados | 6 a 11 |

La instrucción de la profesora (sesión del 16 de noviembre): un solo documento que cuente las Guías 1 a 5 como una historia, con
toda la retroalimentación aplicada, sin pegar las guías y sin nombrarlas ("Guía 1", "Guía 2"...) en el texto.

## Estado final (25 de noviembre de 2026, noche)

Enviado en Coursera el 25 de noviembre a las 22:11 (pendiente de revisión). El archivo enviado es idéntico byte a byte
al `entregas/anteproyecto/Anteproyecto_Grupo26_final.pdf` del repositorio (misma huella SHA-256).

Terminado. Diana escribió el resumen, los beneficios revisados (sección 10) y las conclusiones en el Word y subió el PDF; luego
Camilo aplicó las correcciones finales sobre ese mismo Word: índice actualizado, portada con nombres completos y tutora,
referencias en APA (Inmon, 2005 en lugar de "IBM, 2020a"; Roberts et al., 2017 con todos los autores y DOI) y punto y coma
entre citas múltiples. Resultado en `entregas/anteproyecto/`: PDF de 28 páginas; cuerpo de la página 1 a la 20 (conclusiones
en la 19 y 20, referencias desde la 20, anexos desde la 22). La versión final vive en el Word de `entregas/anteproyecto/`; el
markdown `anteproyecto_borrador.md` quedó como el borrador previo a esas ediciones.

## Estado al 25 de noviembre de 2026, 21:00 (histórico)

Camilo escribió el documento completo hasta las partes de las Guías 1 a 4 y la Guía 5, con toda la retroalimentación aplicada
(qué criterio cumple cada sección y dónde se aplicó cada comentario: [`RUBRICA.md`](RUBRICA.md)).

| Parte | Secciones | Estado |
|---|---|---|
| Guía 1 (20 puntos) | 1. Introducción y problema de negocio; Anexo A (carta ajustada); cronograma (11) | Hecho |
| Guía 2 (18 puntos) | 2. Problema de analytics (requerimientos, fuentes, objetivos, recursos, limitantes); 3. Estado del arte | Hecho |
| Guía 3 (10 puntos) | 5. Riesgos (RBS, riesgos altos con acciones realizables, control de cambios); Anexo G (AMEF completa) | Hecho |
| Guía 4 (24 puntos) | 4. Datos (calidad con claridad y formato separados, limpieza, entendimiento); Anexo B (soportes) | Hecho |
| Guía 5 (20 puntos) | 6. Enfoque, 7. Ejecución, 8. Monitoreo y control, 9. Cierre; Anexos C a F | Hecho |
| Elementos generales y lo que falta (8 puntos) | Portada y resumen; 10. Beneficios revisados; 12. Conclusiones | Hecho por Diana en el Word final |

El Word se genera desde `anteproyecto_borrador.md` con el formato de las entregas anteriores (Calibri 10, tablas con bordes
negros y encabezado gris claro, sin colores) y queda en la carpeta del curso, no en el repositorio.

## Fechas internas

| Cuándo | Qué |
|---|---|
| Lunes 23 nov | Borrador integrado y evaluación técnica en el repositorio y en Drive (Camilo) |
| Martes 24 nov, 20:00 | Cada uno escribe su sección en el Word de Drive (máximo 2 a 3 páginas por sección) |
| Martes 24 nov, 22:00 | Reunión corta (30 min): leer de corrido, unificar cifras y tono |
| Miércoles 25 nov, 18:00 | Revisión final contra la rúbrica y la lista de chequeo; conteo de páginas (máximo 20) |
| Miércoles 25 nov, antes de las 22:00 | PDF y envío en Coursera (Pablo); dejar el PDF en `entregas/anteproyecto/` |

## Cifras únicas (usar estas en todo el documento)

Salen de `datos/scripts/anteproyecto_evaluacion.py` (tablas en `tablas/`, figuras en `figuras/`):
- Panel de la cadena: **60.266 empresa-año, 11.568 empresas y 396 eventos** (2018-2024), prevalencia 0,66 %.
  La Guía 4 reportó 60.263 / 11.565 / 395 (tabla de limpieza paso 10); la diferencia es de 3 filas y 1 evento entre los dos
  cuadernos. En el anteproyecto se usa la cifra reproducible del cuaderno de entendimiento y se dice en una nota.
- Recorte de extremos: 1 % por cola en cada razón, **calculado solo con los años de entrenamiento de cada ventana**.
  En la limpieza (paso 7, 63.557 filas) son **636 valores por cola en cada razón** (tabla de extremos de Diana); la cifra 603
  de la Guía 4 era un error y se elimina.
- Retroprueba 2020-2024 sin fuga: ver la sección 7 del borrador (tabla de comparación de modelos).
