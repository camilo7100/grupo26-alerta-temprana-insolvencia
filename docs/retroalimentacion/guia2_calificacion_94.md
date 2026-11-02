# Entrega de la Guía 2: calificación 94 % (94 / 100 puntos)

Tarea en equipo (Grupo 26, 4 miembros). Enviada el 25 de octubre de 2026, 21:36, con el archivo `Entrega_Guia2_Version_10_paginas.pdf`. Comentarios guardados el 1 de noviembre de 2026.

| Rúbrica | Criterio | Peso | Puntos | Nivel |
|---|---|---|---|---|
| 1 | Planteamiento del problema de Analytics | 60 | 54 | Alto |
| 2 | Proceso (selección y sustento de técnicas) | 30 | 30 | Sobresaliente |
| 3 | Estado del arte | 10 | 10 | Sobresaliente |
| **Total** | | **100** | **94** | |

Para subir de Alto a Sobresaliente en la rúbrica 1 faltó una explicación "completa" (no solo "suficiente") de cómo los resultados apoyan la pregunta de negocio y una descripción "detallada" de los recursos base.

## Retroalimentación del evaluador (texto completo)

Hicieron un buen trabajo al concretar la propuesta, definir con mayor claridad las decisiones que buscan apoyar. Sin embargo, deben validar cuántas empresas cuentan con información financiera suficiente y cuántos eventos de insolvencia se observan en el periodo de estudio, dado que esto condiciona la viabilidad del modelado supervisado. Asimismo, deben asegurar que las variables predictoras correspondan exclusivamente a información disponible al momento de generar la alerta, evitando fugas de información (data leakage) que puedan sobreestimar el desempeño del modelo.

Por otra parte, anticipar deuda en riesgo no implica necesariamente reducir las pérdidas o las provisiones del banco; por tanto, deben explicar cómo se utilizarán las alertas para orientar decisiones y qué indicadores permitirán evaluar una mejora frente al proceso actual. Finalmente, la meta de deuda anticipada se establece a partir de una prueba con solo 60 eventos, más adelante revisen la meta de M1 con el origen móvil completo.

## Qué hay que corregir (para la Guía 3, el video y el anteproyecto)
1. **Viabilidad del modelo supervisado:** reportar cuántas empresas tienen información financiera suficiente y cuántos eventos de insolvencia hay por año en el periodo de estudio.
2. **Fuga de información:** garantizar que cada variable esté disponible en la fecha de la alerta (fecha de publicación de los estados financieros, no fecha de corte).
3. **De la alerta a la pérdida:** explicar qué decisión dispara cada alerta y con qué indicadores se mide la mejora frente al proceso actual (por ejemplo, prueba en paralelo o piloto con grupo de control).
4. **Meta de M1:** recalcularla con validación de origen móvil completa, no con una sola ventana de 60 eventos.
