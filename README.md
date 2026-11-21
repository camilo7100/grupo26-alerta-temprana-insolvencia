# Alerta temprana de insolvencia empresarial: Grupo 26

Anteproyecto del curso *Gerencia de Proyectos de Analytics* (Maestría en Inteligencia Analítica de Datos, Universidad
de los Andes). Este archivo es **el centro**: dice cómo está todo hoy. Se corrige en su sitio cada vez que algo cambia.

**Estado al 21 de noviembre de 2026:** calificadas la Guía 1 (90 %), la Guía 2 (94 %), la Guía 3 (95 %), el video de avance
(91,25 %) y la Guía 4 (100 %). Faltan el anteproyecto (25 nov), el video final (26 nov) y la coevaluación final (29 nov); qué
corregir de cada guía está en `docs/curso_y_entregas.md`. El alcance entregado en el
video y en la Guía 3, y el que usa la Guía 4, es la **cadena de valor inmobiliaria** (constructoras e inmobiliarias más proveedores
de la obra); todas las industrias quedan como apoyo para entrenar y como posible cambio de alcance.

## El proyecto en un párrafo
Un banco pierde dinero cuando una empresa a la que le prestó entra en insolvencia y la detecta tarde. Proponemos una
**lista de vigilancia** que ordena cada año a las empresas por su riesgo de abrir un proceso de insolvencia
(Supersociedades) al año siguiente. Usa solo estados financieros públicos (NIIF) de todas las industrias, para que el comité
de riesgo revise primero a las más riesgosas y actúe antes: pedir información, ajustar cupos, exigir garantías o
provisionar. Detalle completo en [`docs/proyecto.md`](docs/proyecto.md).

## Resultados que sostienen la propuesta (validación de origen móvil, 2020-2024)
| Indicador | Modelo (logística, 11 razones) | Regla simple de apalancamiento |
|---|---|---|
| AUC promedio | **0,83** (0,81 a 0,86 según el año) | 0,78 |
| Quiebras detectadas al revisar el 10 % más riesgoso | **48 %** | — |
| Deuda en riesgo anticipada en ese 10 % | 54 % | 50 % |

- **Panel:** 187.622 empresa-año, 37.165 empresas y 1.531 eventos (2018-2024).
- **Lectura honesta:** el valor está en detectar eventos. La ventaja en deuda es pequeña y cambia según el año.
- **Etiqueta corregida** con la fecha del auto de admisión: 1.059 eventos, AUC 0,85 y 56 % de las quiebras al revisar el
  10 %. Es la que se usa en adelante; detalle en `datos/LEEME_DATOS.md`.
- **Tamaño del problema:** cartera comercial de 414 billones de pesos, con 21,4 billones (5,2 %) en categorías C a E
  (Superfinanciera, junio de 2026).

## Qué hay en el repositorio
| Carpeta o archivo | Contenido |
|---|---|
| `CLAUDE.md` / `AGENTS.md` | Instrucciones cortas y orden de lectura para personas y asistentes de IA |
| `docs/proyecto.md` | Definición vigente: problema, solución, decisiones por alerta, métricas, riesgos, sustento académico |
| `docs/riesgos.md` | Registro de riesgos vigente (RBS, AMEF, plan de respuesta), base de la Guía 3 |
| `docs/curso_y_entregas.md` | Qué pide cada guía, fechas, rúbricas, calificaciones y qué corregir |
| `docs/aprendizajes_guia2.md` | Pruebas, fuentes verificadas, riesgos y literatura de la Guía 2 |
| `docs/retroalimentacion/` | Retroalimentación completa de los evaluadores (Guías 1 a 4 y video de avance) |
| `docs/decisiones/` | Registro histórico de decisiones (por ejemplo, las cinco opciones evaluadas el 1 de noviembre) |
| `datos/` | Instructivo de descarga de todas las fuentes, scripts y resultados ([`datos/LEEME_DATOS.md`](datos/LEEME_DATOS.md)). Los archivos de datos **no se suben**: se bajan en unos minutos con 4 comandos |
| `entregas/` | Solo entregas finales en PDF, por guía |
| `CAMBIOS.md` | Qué cambió, cuándo, por qué y quién (el más nuevo arriba) |

**No va aquí:** archivos de datos (se descargan con el instructivo), Word o Excel editables (Drive), los datos de
vivienda de la Guía 2 ni datos de personas.

## Entregas
| Guía | Tema | Vence | Estado | Archivo |
|---|---|---|---|---|
| 1 | Carta del proyecto y problema de negocio | 18 oct | 90 % | `entregas/guia1/` |
| 2 | Planteamiento del problema de analytics | 25 oct | 94 % | `entregas/guia2/` |
| 3 | RBS y AMEF (riesgos) | 1 nov, 23:59 | Entregada con el alcance del video (cadena de valor inmobiliaria, 26 riesgos); la versión de todas las industrias queda en `docs/riesgos.md` para la ampliación | `entregas/guia3/` · **95 %** |
| Video | Avance del anteproyecto | 1 nov, 23:59 | Entregado · **91,25 %** | `docs/retroalimentacion/video_avance_calificacion_91.md` |
| 4 | Calidad y preprocesamiento de datos (máx. 10 páginas) | 15 nov | Entregada · **100 %** | `docs/guia4/`; cuadernos en `datos/scripts/`; `docs/retroalimentacion/guia4_calificacion_100.md` |
| Anteproyecto | Documento final (incluye la Guía 5: cierre y monitoreo) | 25 nov, 23:59 | Por empezar | — |
| Video final | Presentación del anteproyecto | 26 nov, 23:59 | Por empezar | — |
| Coevaluación final | Individual | 29 nov, 23:59 | Por hacer | — |

## Cómo colaboramos
- **Primera vez:** aceptar la invitación de GitHub (llega al correo o a github.com/notifications) y clonar el repositorio
  (pasos en [`docs/como_trabajar_con_git.md`](docs/como_trabajar_con_git.md)).
- **Siempre:** `git pull` antes de empezar y `git push` al terminar. Un commit por cambio, en español.
- **Avisos:** cada push publica un comentario automático en el issue fijado **"Avisos de cambios"** y menciona al resto
  del equipo, así que a todos les llega el correo o la notificación de GitHub.
- **Con su IA:** abrir esta carpeta en su asistente de IA, el que sea. Lee `CLAUDE.md` o
  `AGENTS.md` y queda con todo el contexto.
