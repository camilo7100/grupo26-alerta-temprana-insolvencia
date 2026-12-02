# Grupo 26: alerta temprana de insolvencia empresarial (MIAD, Uniandes)

Anteproyecto del curso *Gerencia de Proyectos de Analytics* (MIAD, Universidad de los Andes, oct-nov de 2026).
Equipo de 4. Opción aprobada el 1 de noviembre de 2026: **opción A**, un sistema de alerta temprana de insolvencia para la
cartera comercial de un banco, con datos públicos de Supersociedades. **Alcance vigente: la cadena de valor inmobiliaria**
(constructoras e inmobiliarias más proveedores de la obra); todas las industrias es un cambio de alcance propuesto, no aprobado.
**Ahora:** curso terminado (anteproyecto 100 %, video final 95,50 %). Lo siguiente es Proyecto Aplicado: empezar por los
dos ajustes de `docs/retroalimentacion/anteproyecto_calificacion_100.md`.

## Qué leer primero (en este orden)
1. `README.md`: el centro. Cómo está todo hoy (decisión, resultados, entregas, datos, cómo colaborar).
2. `docs/proyecto.md`: definición vigente del proyecto (problema, solución, métricas, riesgos, sustento).
3. `docs/curso_y_entregas.md`: qué pide cada guía, fechas, rúbricas y retroalimentación recibida.
   `docs/riesgos.md`: registro de riesgos vigente (RBS y AMEF).
4. Las primeras entradas de `CAMBIOS.md`.
5. Solo los archivos de la tarea: `datos/LEEME_DATOS.md` si es de datos; `docs/retroalimentacion/` si es de corregir.

## Reglas del proyecto
- **Solo datos públicos y verificables.** Cada cifra lleva su fuente (id de datos.gov.co, entidad o referencia académica).
  Los datos internos de un banco son limitación declarada, no se inventan.
- **Sin fuga de información:** una variable solo vale si existía en la fecha de la alerta (fecha de radicación de los
  estados financieros, no `fecha_corte`).
- **Aquí van contexto, código, instructivos y entregas finales en PDF.** No se suben archivos de datos (se bajan con
  `datos/LEEME_DATOS.md`) ni Excel editables. Desde el 25 nov el equipo guarda en `entregas/` el PDF final y su Word.
- **Un centro, sin apilar:** lo vigente se corrige en `README.md` o `docs/proyecto.md`; lo histórico va a `docs/decisiones/`.
- **Cada cambio en la misma tarea:** commit en español (título qué cambió; cuerpo por qué) + entrada en `CAMBIOS.md`
  (la más nueva arriba) + actualizar el centro si cambió el estado.
- Sin marcas de herramientas de IA en commits, documentos ni entregas.
- Si se agrega o cambia una fuente: script en `datos/scripts/` + fila en las secciones 2 y 3 de `datos/LEEME_DATOS.md`
  (enlace, cómo se baja, filas esperadas, deficiencias) + resultados esperados en la sección 4.

## Cómo reproducir
Desde `datos/`, con Python 3 (pandas, pyarrow, scikit-learn, requests, openpyxl), en este orden:
`scripts/descargar_fuentes.py .`, `scripts/descargar_conceptos_con_tilde.py .`, `scripts/bajar_caratula.py` y
`scripts/microanalisis.py` (cada uno con `python -I`). Los números que deben salir están en `datos/LEEME_DATOS.md`, sección 4.

## Trampas que ya costaron
- En los NIIF del portal las tildes llegan como un carácter dañado (U+FFFD): los conceptos con tilde se piden con
  `LIKE` y se normalizan al leer (`descargar_conceptos_con_tilde.py`, `microanalisis.py`).
- 2015 y 2016 usan otros nombres de concepto: el panel empieza en 2017-2018.
- La base de insolvencia solo trae procesos vigentes (14,5 % sale en dos años): unir y archivar los cortes mensuales.
- Su campo de año es el del acuerdo en las reorganizaciones en ejecución: la etiqueta se arma con la fecha del auto de
  admisión (corte de octubre de 2026 en adelante).
- Solo el 49 % de los procesos de insolvencia cruza por NIT con los NIIF.
- La meta de la Guía 2 (77 % de deuda en riesgo) salió de 60 eventos y no se sostiene con origen móvil (54 % frente a 50 %).
- La deuda en riesgo de un año puede depender de una sola empresa (en 2020, una obra civil tiene el 92 %): M1 se resume con la
  mediana anual y el beneficio se calcula incremental frente a la regla de apalancamiento, sin 2020.
- Los modelos con pesos balanceados ordenan bien pero no dan probabilidades reales: recalibrar (Platt o isotónica) antes de
  usarlas en la pérdida esperada.
