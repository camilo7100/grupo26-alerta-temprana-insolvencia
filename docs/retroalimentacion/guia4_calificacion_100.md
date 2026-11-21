# Entrega de la Guía 4: calificación y comentarios

- **Calificación:** 100 % (90 / 90 puntos).
- **Enviado:** 15 de noviembre de 2026, 23:50 (hora de Colombia). Equipo: Grupo 26, 4 miembros.

## Rúbrica

| Dimensión | Puntos | Nivel |
|---|---|---|
| Características de calidad de los datos | 10 / 10 | Sobresaliente |
| Procesos de limpieza | 45 / 45 | Sobresaliente |
| Procesos de entendimiento de datos | 35 / 35 | Sobresaliente |

## Retroalimentación (texto de la evaluadora)

> Buen trabajo! La entrega mantiene una buena coherencia entre la calidad, la limpieza y el entendimiento de los datos, así como su conexión con el problema de negocio.
>
> Como mejora menor, en la Tabla 1 las características de claridad y formato aparecen fusionadas. Les recomiendo separarlas para que cada una tenga su propia evaluación y conclusión.
>
> En limpieza, hay dos aspectos por corregir. Primero, en el párrafo sobre el tratamiento de valores extremos reportan 603 y 636 valores recortados por cola, por lo que no queda claro cuál es la cifra correcta. Segundo, los percentiles de acotamiento y las medianas parecen calcularse sobre todo el panel, incluidos los años de prueba de la validación temporal. Les recomiendo calcular estas transformaciones únicamente con los datos de entrenamiento de cada ventana y aplicar los parámetros obtenidos a los datos de prueba correspondientes, para evitar fuga de información (data leakage).
>
> Por último, pueden fortalecer los anexos técnicos incorporando en el documento, al menos, las tablas de calidad y de limpieza generadas en el cuaderno, de manera que sea más fácil verificar los resultados reportados.

## Qué corregir para el anteproyecto

1. **Separar claridad y formato** en la tabla de calidad (Tabla 1), cada una con su evaluación y conclusión.
2. **Una sola cifra de valores recortados** por cola (el informe dice 603 y 636): volver a contar en el cuaderno y dejar la correcta.
3. **Sin fuga en la limpieza:** calcular los percentiles de recorte (p1-p99) y las medianas de imputación solo con los años de
   entrenamiento de cada ventana del origen móvil, y aplicar esos parámetros a los años de prueba. Hoy se calculan sobre todo
   el panel. Hay que volver a correr la validación y actualizar las cifras (AUC y captura en el 10 % más riesgoso).
4. **Anexos:** poner en el documento las tablas de calidad y de limpieza del cuaderno.
