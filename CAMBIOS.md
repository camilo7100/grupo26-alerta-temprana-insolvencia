# Registro de cambios

El más nuevo arriba. Por cambio: qué, por qué, dónde (commit, archivos o herramienta) y quién.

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
