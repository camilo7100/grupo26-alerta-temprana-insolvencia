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

## Reparto (sigue los roles de la carta del proyecto)

| Quién | Rol en la carta | Secciones | Estado |
|---|---|---|---|
| **Camilo Ruiz** | Modelación analítica | 2. Problema de analytics · 3. Estado del arte · 6. Enfoque y preselección de modelos · 7. Ejecución y evaluación · 8. Monitoreo y control · 9. Cierre · 11. Cronograma · Anexos C, D y E · evaluación técnica y financiera (`datos/scripts/anteproyecto_evaluacion.py`) · integración | **Hecho** (borrador completo, falta la revisión del equipo) |
| **Diana Marcela** | Líder del proyecto y problema de negocio | Portada · Resumen · 1. Introducción y problema de negocio · 12. Conclusiones · Anexo A (carta del proyecto ajustada) | Pendiente |
| **Miguel Ángel** | Datos y viabilidad | 4. Datos: fuentes, calidad, preparación y entendimiento · Anexo B (con las tablas de calidad y limpieza que hizo Diana para la Guía 4) | Pendiente |
| **Pablo** | Beneficios, criterios de éxito y contexto | 5. Riesgos · 10. Beneficios esperados revisados · formato final, PDF y envío | Pendiente |

**Presupuesto de páginas** (el borrador ya ocupa unas 10 con las secciones de Camilo): portada y resumen 1; introducción 2;
datos 3; riesgos 1,5; beneficios 0,75; conclusiones 0,5. Si nos pasamos de 20, se mueven tablas a los anexos (no cuentan).

**Dónde se escribe:** el Word `Anteproyecto_Grupo26_borrador.docx` en Drive (lo genera Camilo desde
`anteproyecto_borrador.md`). Para no pisarse, cada uno escribe solo dentro de su sección y borra su recuadro gris al terminar.

Cada sección pendiente tiene, dentro del borrador, un recuadro **"Por completar"** con lo que pide la rúbrica, la
retroalimentación que hay que aplicar y de dónde sacar cada cifra. Se puede reasignar entre nosotros; lo importante es que
cada sección tenga dueño.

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
  En el panel completo equivale a **603 valores por cola y por razón** (1 % de 60.266); la cifra 636 de la Guía 4 se elimina.
- Retroprueba 2020-2024 sin fuga: ver la sección 7 del borrador (tabla de comparación de modelos).
