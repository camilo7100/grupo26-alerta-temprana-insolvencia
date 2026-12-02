# Registro de cambios

El más nuevo arriba. Por cambio: qué, por qué, dónde (commit, archivos o herramienta) y quién.

## 2026-12-02: calificaciones finales del anteproyecto y del video (Camilo)
- **Qué:** se guardaron la rúbrica y los comentarios del anteproyecto (100 %, 104/104, todo en Sobresaliente) y del video
  final (95,50 %: solo se perdieron 4,5 puntos en calidad, por cambios de volumen y ruido en el audio). `README.md`,
  `CLAUDE.md` y `docs/curso_y_entregas.md` quedan con el curso terminado y con los dos ajustes que la evaluadora pide para
  Proyecto Aplicado: tratar aparte la cobertura de intereses de las empresas sin deuda y poner el criterio de pendiente de
  calibración en la Tabla 16.
- **Por qué:** el curso terminó y el equipo sigue con el mismo proyecto en Proyecto Aplicado.
- **Dónde:** `docs/retroalimentacion/anteproyecto_calificacion_100.md`, `docs/retroalimentacion/video_final_calificacion_95.md`,
  `README.md`, `CLAUDE.md`, `docs/curso_y_entregas.md` (textos de las páginas de comentarios de Coursera, 2 de diciembre).

## 2026-12-01: el repositorio pasa a ser público (Camilo)
- **Qué:** la visibilidad del repositorio en GitHub cambió de privado a público. No se tocó ningún archivo del código ni de las
  entregas.
- **Por qué:** la monitora tiene que revisar el repositorio y no podía verlo mientras era privado.
- **Dónde:** configuración del repositorio en GitHub (`gh repo edit --visibility public`); comprobado sin iniciar sesión.
- **Antes de abrirlo se revisó:** el historial no tiene claves ni tokens, y no se subieron datos crudos (solo tablas de
  resultados agregados). Quedan visibles los correos de los autores de los commits y, en la salida de un notebook de la Guía 4,
  el correo de contacto de una empresa del registro público de Supersociedades.
- **Para deshacerlo:** `gh repo edit camilo7100/grupo26-alerta-temprana-insolvencia --visibility private --accept-visibility-change-consequences`.

## 2026-11-25 (noche): presentación y guion del video final (Camilo)
- **Qué:** `entregas/anteproyecto/Presentacion_final_Grupo26.pptx` (la de Diana, con su estilo): sin jerga técnica (el AUC se
  cambió por la deuda anticipada, 83 % frente a 67 %; "sin fuga" por "como en la realidad"; SHAP por "explican cada alerta"),
  396 eventos en lugar de 395 (la cifra del panel del modelo, igual que en la diapositiva 7) y una diapositiva nueva de cierre
  (entregables, presupuesto, riesgos y conclusión) hecha con formas de la misma presentación. Las notas del orador tienen el
  guion por Persona 1 a 4, sin nombres. `Guion_video_final_Grupo26.md` y `.docx`: roles, cómo cumple cada criterio, cómo grabar
  y el diálogo por diapositiva con tiempos (647 palabras, unos 4:40 a 145 palabras por minuto).
- **Por qué:** la profesora pidió una historia de consultores para un ejecutivo con contexto, pregunta, hallazgos de los datos,
  qué se hará, cronograma, presupuesto, plan de trabajo, entregables y roles, sin métricas técnicas (sesión del 16 de
  noviembre); la evaluadora del video de avance pidió un esquema problema-datos-técnica-métrica, íconos y gráficas en los datos,
  no nombrar las guías y audio parejo; duración de 5 minutos ± 5 segundos.
- **Dónde:** este commit; README actualizado. Script de edición en el PC (no se sube).

## 2026-11-25, 22:11: anteproyecto enviado en Coursera (equipo)
- **Qué:** se envió `entregas/anteproyecto/Anteproyecto_Grupo26_final.pdf`; se descargó el archivo cargado en Coursera y su
  huella SHA-256 coincide con la del repositorio (aa212026…). Estado: a la espera de calificación.
- **Dónde:** Coursera, tarea "Entrega del anteproyecto"; README y REPARTO actualizados.

## 2026-11-25 (noche): correcciones finales del anteproyecto sobre el Word de Diana (Camilo)
- **Qué:** en `entregas/anteproyecto/Anteproyecto_Grupo26_borrador.docx` (la versión de Diana, con su resumen, sección 10 y
  conclusiones, que se conservan) se actualizó el índice (Google Docs lo dejó con las páginas viejas y con una instrucción que
  Word no reconocía), se completó la portada (nombres completos y tutora), se corrigió la referencia del libro de granularidad
  (Inmon, 2005; antes "IBM, 2020a"), se escribió Roberts et al. (2017) con todos los autores y DOI como pide APA 7 y se volvió a
  poner punto y coma entre citas múltiples dentro de un paréntesis (se habían cambiado por comas). Se regeneró
  `Anteproyecto_Grupo26_final.pdf` con Word: 28 páginas, cuerpo de 20 (referencias desde la 20, anexos desde la 22).
- **Por qué:** revisión final contra la rúbrica: el criterio de estructura pide todas las referencias en APA y un documento
  ordenado; el índice desactualizado y las dos referencias mal escritas eran lo único que podía restar.
- **Dónde:** este commit; script de corrección y verificación hechos en el PC (no se suben). README, CLAUDE.md, REPARTO.md y
  RUBRICA.md actualizados con el estado final. El markdown del borrador se guarda tal como estaba antes de las ediciones finales.

## 2026-11-25: anteproyecto con las partes de las Guías 1 a 4 y toda la retroalimentación aplicada (Camilo)
- **Qué:**
  - `docs/anteproyecto/anteproyecto_borrador.md`: se escribieron la sección 1 (contexto con cifras públicas, necesidad,
    pregunta de negocio, interesados, criterios de éxito y métricas de desempeño), las fuentes, objetivos del análisis y
    limitantes de la sección 2, la sección 4 (calidad con claridad y formato separados, cascada de limpieza, recorte de 636
    valores por cola, corrección de fuga, entendimiento justificado frente a los requerimientos), la sección 5 (RBS, riesgos
    altos con acciones realizables y estado, detección de 1.2.3 y 1.2.4 corregida a 9, control de cambios, lo que se atiende
    en esta etapa y lo posterior), el Anexo A (carta del proyecto ajustada, con nombres completos y la tutora), el Anexo B
    (indicadores de calidad, tabla de extremos, técnicas de INFORMS) y el Anexo G (AMEF completa de 26 riesgos). Responsable
    por fase en el cronograma de implementación y referencias APA de todo lo citado (Kano, Hillson, Chapman, IBM, James...).
  - `docs/anteproyecto/RUBRICA.md`: la rúbrica oficial del anteproyecto (el PDF del curso es solo imágenes) transcrita, con la
    sección que cumple cada criterio y dónde se aplicó cada comentario de los evaluadores.
  - `datos/scripts/anteproyecto_rbs.py` y `docs/anteproyecto/figuras/a05_rbs.png`: RBS redibujada con la detección corregida.
  - `docs/anteproyecto/REPARTO.md`: estado actualizado (solo faltan resumen, beneficios revisados y conclusiones) y la cifra
    única de recorte corregida a 636 por cola (la de 603 era un error; sale de la tabla de extremos de Diana).
- **Por qué:** el anteproyecto se califica con las rúbricas de las Guías 1 a 4 (72 de 100 puntos) además de la Guía 5, y el
  equipo no alcanzó a escribir sus secciones. El Word sigue el formato de las entregas anteriores (Calibri 10, tablas con bordes
  negros y encabezado gris claro, sin colores).
- **Dónde:** archivos citados y `README.md`. El Word y el PDF del borrador quedan en la carpeta del curso (no en el repositorio).

## 2026-11-23: anteproyecto, evaluación sin fuga y borrador integrado con reparto (Camilo)
- **Qué:**
  - `datos/scripts/anteproyecto_evaluacion.py`: retroprueba de origen móvil 2020-2024 **sin fuga** (recortes p1-p99 y
    medianas solo con los años de entrenamiento de cada ventana); árboles potenciados frente a logística; Z″ de Altman y
    O-score de Ohlson como líneas base; calibración (Platt); punto de operación (tamaño de la lista frente a alertas por
    evento); diagnóstico de 2020 y 2024; límites de una carta de control p; M1 por año; estudio financiero (VPN, TIR,
    beneficio/costo, sensibilidad a la adopción). Tablas `docs/anteproyecto/tablas/a01`–`a10` y figuras `a01`–`a04`.
  - Resultados: la fuga no cambiaba nada material (AUC ±0,0008). Árboles: AUC 0,857, 56,5 % de las insolvencias en el 10 %,
    30,4 alertas por evento (cumple las tres metas; falta recalibrar, pendiente 0,52). Logística: 0,832, 49,1 %, 35,0
    (bien calibrada). Altman y Ohlson: AUC 0,72-0,73. VPN base de 4.711 millones a 5 años; equilibrio con 14 % de adopción.
  - `docs/anteproyecto/anteproyecto_borrador.md`: documento integrado con la estructura que pidió la profesora el 16 de
    noviembre. Escritas las secciones 2, 3, 6 a 9 y 11 y los anexos C a F; las de Diana, Miguel y Pablo tienen un recuadro
    "Por completar" con la rúbrica, la retroalimentación que deben aplicar y de dónde sale cada cifra.
  - `docs/anteproyecto/REPARTO.md`: reparto según los roles de la carta, fechas internas y cifras únicas (incluye las 603
    observaciones recortadas por cola, que reemplazan el 636 de la Guía 4).
  - `CLAUDE.md` ya no dice "todas las industrias": el alcance vigente es la cadena; todas las industrias es un cambio propuesto.
- **Por qué:** el anteproyecto vence el 25 de noviembre y vale 40 % del curso; la Guía 5 (28 de 100 puntos) pide enfoque,
  métodos, ejecución con métricas, monitoreo y control, cierre, cronograma ajustado y beneficios revisados, y la Guía 4 pidió
  quitar la fuga de la limpieza. M1 se resume con la mediana anual porque en 2020 una sola obra civil tiene el 92 % de la deuda.
- **Dónde:** archivos citados, `README.md` y `docs/proyecto.md`. El Word del borrador (generado con pandoc desde el markdown)
  va a Drive, no al repositorio.

## 2026-11-21: calificación de la Guía 4 y calendario final (Camilo)
- **Qué:** la Guía 4 sacó 100 % (90/90). Su retroalimentación quedó en `docs/retroalimentacion/guia4_calificacion_100.md`.
  Se agregó al calendario el video final (26 nov) y la coevaluación final (29 nov), y se anotó que la Guía 5 va dentro del
  anteproyecto.
- **Por qué:** los cuatro comentarios de la evaluadora hay que corregirlos en el anteproyecto (25 nov). El más importante:
  los percentiles de recorte y las medianas se calculan sobre todo el panel, lo que es fuga de información en la validación
  de origen móvil; hay que recalcularlos por ventana y actualizar las cifras del modelo.
- **Dónde:** `docs/retroalimentacion/guia4_calificacion_100.md`, `docs/curso_y_entregas.md` y `README.md`.

## 2026-11-15: Guía 4, Parte III (entendimiento) y conclusiones (Camilo)
- **Qué:**
  - `datos/scripts/guia4_entendimiento.ipynb`, ejecutado con resultados: reconstruye el panel limpio con los mismos pasos de la
    Parte II de Diana (60.266 empresa-año, 11.568 empresas y 396 eventos, frente a 60.263, 11.565 y 395 en su tabla) y hace la
    Parte III: estadísticas, segmentación por subsector y tamaño, k-medias, variables importantes, PCA y validación con origen móvil.
  - Resultados clave: el perfil endeudado concentra el 79 % de los eventos; variables más fuertes: apalancamiento, ROA, deuda
    financiera y efectivo (AUC 0,70-0,74); AUC 0,83 y 49,4 % de los eventos en el 10 % más riesgoso.
  - Tablas `docs/guia4/tablas/t01`–`t12` (CSV) y figuras `docs/guia4/figuras/f01`–`f05` para el informe.
  - `docs/guia4/LEEME_GUIA4.md`: qué insumo va en cada parte del informe y las cifras clave.
  - `datos/scripts/descargar_cortes_insolvencia.py`: baja los 44 cortes publicados (Colab no puede: el sitio lo bloquea).
- **Por qué:** la Guía 4 vence hoy; el cuaderno de Diana tenía la Parte III vacía y en GitHub le faltaba la celda que une los
  cortes (`insolvencia_all`). Sus Partes I y II, con tablas, están en su Colab y en Drive y todavía no se han subido aquí.
- **Dónde:** archivos citados, `README.md`, `datos/LEEME_DATOS.md` y `docs/curso_y_entregas.md`. No se modificó el cuaderno de Diana.

## 2026-11-08: calificaciones de la Guía 3 y del video, y PDF entregado (Camilo)
- **Qué:** la Guía 3 sacó 95 % y el video de avance 91,25 %. Su retroalimentación quedó en
  `docs/retroalimentacion/guia3_calificacion_95.md` y `docs/retroalimentacion/video_avance_calificacion_91.md`, y el PDF
  entregado en `entregas/guia3/Guia3_Grupo26_RBS_AMEF_Entrega.pdf` (versión de la cadena de valor inmobiliaria).
- **Por qué:** son insumos directos para la Guía 4 y el anteproyecto. Puntos clave: presentar la ampliación como cambio de
  alcance, separar lo que cabe en el curso de lo posterior, corregir la detección de 1.2.3 y 1.2.4, y en el video final
  mejorar los apoyos visuales (esquema problema-datos-técnicas-métricas) y no mencionar las guías.
- **Dónde:** `docs/retroalimentacion/`, `entregas/guia3/`, `docs/curso_y_entregas.md` y `README.md`.

## 2026-11-01: Guía 3 ajustada al alcance del video, cadena de valor inmobiliaria (Camilo)
- **Qué:** `datos/scripts/micro_cadena_inmobiliaria.py` y sus resultados en `datos/procesados/micro_cadena_resultados.txt`.
  - **Cadena:** núcleo de constructoras e inmobiliarias (CIIU 41-43 y 68) más proveedores de la obra (canteras, minerales
    no metálicos, siderurgia, estructuras metálicas, comercio de materiales y ferretería, arquitectura e ingeniería,
    alquiler de maquinaria).
  - **Cifras:** 789 procesos del núcleo y 328 de proveedores (2017-2026); panel 2018-2024 con 61.215 empresa-año,
    11.748 empresas y 458 eventos; supervivencia: sale el 14,2 %; el 58,5 % de los eventos ya estaba admitido.
  - **Modelo:** AUC 0,80 y 41 % de eventos en el 10 % con la etiqueta original; 0,83 y 49 % con la fecha de admisión.
    Entrenar con todas las industrias y evaluar en la cadena da lo mismo (0,82).
- **Por qué:** el video de avance ya grabado presenta la cadena de valor inmobiliaria, así que la Guía 3 entregada usa
  ese alcance (26 riesgos, 5 altos; Spearman de 0,86 con la matriz de probabilidad e impacto). La ampliación a todas las
  industrias se presentará a la monitoría la semana del 8 de noviembre; su registro sigue en `docs/riesgos.md`.
- **Dónde:** script nuevo, `.gitignore`, `datos/LEEME_DATOS.md` y `README.md`. El Word y el PDF se comparten por Drive.

## 2026-11-01: registro de riesgos de la Guía 3 (Camilo)
- **Qué:** `docs/riesgos.md`, con la RBS de 3 niveles, la AMEF de 23 riesgos y el plan de respuesta.
  - **Niveles:** 4 altos (1.1.1 etiqueta tardía, 1.1.2 sesgo de supervivencia, 2.1.1 fuga por fecha, 3.1.1 valor de
    negocio no demostrado), 13 medios y 6 bajos.
  - **Segunda metodología:** probabilidad × impacto en horas. Spearman de 0,90 con el RPN y los mismos cinco primeros.
  - **Exposición esperada:** 305 h sin tratamiento y 189 h con el plan, que cuesta 64 h y cabe en las 320 h.
- **Por qué:** es la base de la entrega de la Guía 3. El Word de 6 páginas se comparte por Drive y no se sube al
  repositorio; el PDF va a `entregas/guia3/` cuando se envíe.
- **Dónde:** `docs/riesgos.md`; referencias en `docs/proyecto.md`, `README.md`, `docs/curso_y_entregas.md` y `CLAUDE.md`.

## 2026-11-01: la etiqueta se arma con la fecha de admisión y se mide el sesgo de supervivencia (Camilo)
- **Qué:** se revisaron los cortes de la base de insolvencia. Supersociedades publica cortes mensuales desde julio de 2024.
  - **Etiqueta tardía:** en las reorganizaciones en ejecución (56 % de la base), el "año de apertura" es el año del
    acuerdo, en promedio 1,3 años después de la admisión. El 62 % de los eventos del panel (949 de 1.531) ya estaba
    admitido en el año de sus estados o antes.
  - **Etiqueta corregida:** con la fecha del auto de admisión, que el corte de octubre de 2026 publica por primera vez,
    quedan 1.059 eventos, AUC 0,852 (antes 0,831) y 55,8 % de eventos al revisar el 10 % (antes 47,8 %).
  - **Supervivencia:** el 14,5 % de los procesos del corte de julio de 2024 ya no está en el de julio de 2026.
- **Por qué:** responde de frente al comentario de fuga de información de la Guía 2 y alimenta la AMEF de la Guía 3,
  donde son riesgos de RPN alto.
- **Dónde:**
  - `datos/scripts/micro_etiqueta_fecha_admision.py` (nuevo) y `datos/procesados/micro_etiqueta_resultados.txt`;
  - `descargar_fuentes.py` baja los cortes de julio de 2024, julio de 2026 y octubre de 2026;
  - `datos/LEEME_DATOS.md`, `docs/proyecto.md`, `README.md` y `CLAUDE.md`.

## 2026-11-01: verificación de que los datos se reconstruyen desde cero (Camilo)
- **Qué:** se corrieron los 4 comandos del instructivo en una carpeta vacía (17 minutos, 37 archivos, 146 MB).
  - El panel y la validación de origen móvil salieron idénticos a los originales: 1.531 eventos y AUC promedio de 0,83.
  - Se actualizó `datos/procesados/microanalisis_resultados.txt`; su inventario ya lista solo las fuentes de la opción A.
- **Por qué:** los datos no se suben al repositorio, así que el instructivo tiene que bastar para reconstruirlos.
- **Dónde:** `datos/LEEME_DATOS.md` (sección 1) y `datos/procesados/microanalisis_resultados.txt`.

## 2026-11-01: corrige el aviso automático de cambios (Camilo)
- **Qué:** el aviso ahora consulta a la API los archivos de cada commit.
- **Por qué:** el evento de push no siempre trae esa lista y el primer aviso falló (`c.added is not iterable`).
- **Dónde:** `.github/workflows/avisar-cambios.yml`.

## 2026-11-01: creación del repositorio compartido (Camilo)
- **Qué:** repositorio privado `grupo26-alerta-temprana-insolvencia` con todo el contexto del proyecto aprobado
  (opción A):
  - centro (`README.md`), definición del proyecto, calendario y rúbricas;
  - retroalimentación de las Guías 1 y 2, aprendizajes y registro de las opciones evaluadas;
  - instructivo completo de descarga de los datos públicos (Supersociedades, Superfinanciera, FNG, SECOP), con
    enlaces, deficiencias, eficiencias, scripts y resultados esperados;
  - entregas finales en PDF.
- **Por qué:** que los cuatro integrantes, y sus asistentes de IA, trabajen con el mismo contexto y se enteren de cada cambio.
- **Dónde:**
  - primer commit;
  - aviso automático en `.github/workflows/avisar-cambios.yml` (comenta en el issue fijado "Avisos de cambios").
- **Notas sobre el contenido:**
  - por decisión del equipo **no se sube ningún archivo de datos**: se reconstruyen con `datos/LEEME_DATOS.md`;
  - la descarga de la base de insolvencia (corte de julio de 2026) quedó automatizada en `descargar_fuentes.py`;
  - de la Superfinanciera (`u2wk-tfe3`, 125 MB) se guardan solo las 20 columnas de cartera comercial;
  - los datos de vivienda de la Guía 2 quedaron fuera del repositorio.
- **Entregas de la Guía 1:** los PDF se exportaron de los archivos finales (los PDF enviados no estaban guardados).
