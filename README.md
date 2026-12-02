# Alerta temprana de insolvencia empresarial: Grupo 26

Anteproyecto del curso *Gerencia de Proyectos de Analytics* (Maestría en Inteligencia Analítica de Datos, Universidad
de los Andes). Este archivo es **el centro**: dice cómo está todo hoy. Se corrige en su sitio cada vez que algo cambia.

**Estado al 2 de diciembre de 2026: curso terminado y todo calificado.** Guía 1 90 %, Guía 2 94 %, Guía 3 95 %, video de
avance 91,25 %, Guía 4 100 %, **anteproyecto 100 %** y **video final 95,50 %** (bloque del proyecto: 96,73 %). Lo que hay que
resolver primero en Proyecto Aplicado está en [`docs/retroalimentacion/anteproyecto_calificacion_100.md`](docs/retroalimentacion/anteproyecto_calificacion_100.md)
(cobertura de intereses de las empresas sin deuda y criterio de calibración en la Tabla 16).
**Anteproyecto (25 nov):** documento con las Guías 1 a 5 y la retroalimentación aplicada, PDF final y su Word en
[`entregas/anteproyecto/`](entregas/anteproyecto/) (estado en [`docs/anteproyecto/REPARTO.md`](docs/anteproyecto/REPARTO.md);
rúbrica oficial transcrita y dónde se cumple cada criterio en [`docs/anteproyecto/RUBRICA.md`](docs/anteproyecto/RUBRICA.md)).
Después: video final (26 nov) y coevaluación final (29 nov). El alcance entregado en el
video y en la Guía 3, y el que usa la Guía 4, es la **cadena de valor inmobiliaria** (constructoras e inmobiliarias más proveedores
de la obra); todas las industrias quedan como apoyo para entrenar y como posible cambio de alcance.

## El proyecto en un párrafo
Un banco pierde dinero cuando una empresa a la que le prestó entra en insolvencia y la detecta tarde. Proponemos una
**lista de vigilancia** que ordena cada año a las empresas por su riesgo de abrir un proceso de insolvencia
(Supersociedades) al año siguiente. Usa solo estados financieros públicos (NIIF) de todas las industrias, para que el comité
de riesgo revise primero a las más riesgosas y actúe antes: pedir información, ajustar cupos, exigir garantías o
provisionar. Detalle completo en [`docs/proyecto.md`](docs/proyecto.md).

## Resultados que sostienen la propuesta (cadena de valor inmobiliaria, origen móvil 2020-2024, sin fuga)
| Modelo | AUC [IC 95 %] | Insolvencias en el 10 % revisado | Alertas por insolvencia capturada | Deuda en riesgo anticipada (mediana anual) |
|---|---|---|---|---|
| Árboles potenciados (candidato) | **0,857** [0,836-0,877] | **56,5 %** | **30,4** | 83 % |
| Logística regularizada (alternativa explicable) | 0,832 [0,809-0,854] | 49,1 % | 35,0 | 89 % |
| Regla de apalancamiento (proceso actual) | 0,760 | 31,0 % | 55,3 | 67 % |
| Z″ de Altman / O-score de Ohlson | 0,723 / 0,731 | 31,0 % / 27,7 % | 55 / 62 | 49 % / 10 % |

- **Panel:** 60.266 empresa-año, 11.568 empresas y 396 eventos (2018-2024), prevalencia 0,66 %.
- **Metas** (AUC 0,80; 45 % de insolvencias; 32 alertas por evento): solo el candidato cumple las tres; aún debe recalibrarse
  (pendiente de calibración 0,52). La logística está bien calibrada (1,04).
- **Fuga corregida:** recortes y medianas solo con los años de entrenamiento de cada ventana; el AUC cambia menos de 0,001.
- **Estudio financiero** (banco con 12 % de la cartera, supuestos en el Anexo D del borrador): VPN de 4.711 millones a 5 años,
  relación beneficio/costo de 3,3; positivo desde una adopción del 14 %.
- Todo sale de `datos/scripts/anteproyecto_evaluacion.py` (tablas y figuras en `docs/anteproyecto/`). Los resultados de todas
  las industrias (AUC 0,83-0,85) quedan como referencia para el cambio de alcance propuesto.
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
| `docs/retroalimentacion/` | Retroalimentación completa de los evaluadores (Guías 1 a 4, video de avance, anteproyecto y video final) |
| `docs/anteproyecto/` | Borrador del anteproyecto (markdown, hasta antes de las ediciones finales en el Word), rúbrica oficial transcrita con dónde se cumple cada criterio, estado, tablas y figuras |
| `docs/decisiones/` | Registro histórico de decisiones (por ejemplo, las cinco opciones evaluadas el 1 de noviembre) |
| `datos/` | Instructivo de descarga de todas las fuentes, scripts y resultados ([`datos/LEEME_DATOS.md`](datos/LEEME_DATOS.md)). Los archivos de datos **no se suben**: se bajan en unos minutos con 4 comandos |
| `entregas/` | Solo entregas finales en PDF, por guía |
| `CAMBIOS.md` | Qué cambió, cuándo, por qué y quién (el más nuevo arriba) |

**No va aquí:** archivos de datos (se descargan con el instructivo), Excel editables (Drive), los datos de
vivienda de la Guía 2 ni datos de personas.

## Entregas
| Guía | Tema | Vence | Estado | Archivo |
|---|---|---|---|---|
| 1 | Carta del proyecto y problema de negocio | 18 oct | 90 % | `entregas/guia1/` |
| 2 | Planteamiento del problema de analytics | 25 oct | 94 % | `entregas/guia2/` |
| 3 | RBS y AMEF (riesgos) | 1 nov, 23:59 | Entregada con el alcance del video (cadena de valor inmobiliaria, 26 riesgos); la versión de todas las industrias queda en `docs/riesgos.md` para la ampliación | `entregas/guia3/` · **95 %** |
| Video | Avance del anteproyecto | 1 nov, 23:59 | Entregado · **91,25 %** | `docs/retroalimentacion/video_avance_calificacion_91.md` |
| 4 | Calidad y preprocesamiento de datos (máx. 10 páginas) | 15 nov | Entregada · **100 %** | `docs/guia4/`; cuadernos en `datos/scripts/`; `docs/retroalimentacion/guia4_calificacion_100.md` |
| Anteproyecto | Documento final (incluye la Guía 5: cierre y monitoreo) | 25 nov, 23:59 | Entregado · **100 %** (104/104) | `entregas/anteproyecto/`; `docs/retroalimentacion/anteproyecto_calificacion_100.md` |
| Video final | Presentación del anteproyecto | 26 nov, 23:59 | Entregado · **95,50 %** (solo se perdió calidad de audio) | https://youtu.be/SI7agguqixI; presentación y guion en `entregas/anteproyecto/`; `docs/retroalimentacion/video_final_calificacion_95.md` |
| Coevaluación final | Individual | 29 nov, 23:59 | 100 % (nota de Camilo) | — |

## Cómo colaboramos
- **Primera vez:** aceptar la invitación de GitHub (llega al correo o a github.com/notifications) y clonar el repositorio
  (pasos en [`docs/como_trabajar_con_git.md`](docs/como_trabajar_con_git.md)).
- **Siempre:** `git pull` antes de empezar y `git push` al terminar. Un commit por cambio, en español.
- **Avisos:** cada push publica un comentario automático en el issue fijado **"Avisos de cambios"** y menciona al resto
  del equipo, así que a todos les llega el correo o la notificación de GitHub.
- **Con su IA:** abrir esta carpeta en su asistente de IA, el que sea. Lee `CLAUDE.md` o
  `AGENTS.md` y queda con todo el contexto.
