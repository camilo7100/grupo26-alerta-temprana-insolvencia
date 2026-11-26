# Guion del video final: alerta temprana de insolvencia en la cadena de valor inmobiliaria

Grupo 26 · Gerencia de Proyectos de Analytics · video de 5 minutos (vence el jueves 26 de noviembre de 2026, 23:59).
Se graba con `Presentacion_final_Grupo26.pptx`; este mismo diálogo está en las notas del orador de cada diapositiva.

## Quién es cada persona

| Persona | Rol en el proyecto (diapositiva 1) | Diapositivas que narra |
|---|---|---|
| Persona 1 | Líder del proyecto y problema de negocio | 1, 2, 3, 4 y el cierre de la 12 |
| Persona 2 | Datos y viabilidad | 5, 6 y 7 |
| Persona 3 | Modelación y validación | 8, 9 y 11 |
| Persona 4 | Beneficios y documentación | 10 y 12 |

Cada uno dice su nombre en la diapositiva 1 donde el guion dice [nombre].

## Qué califican y cómo lo cumple este video

Rúbrica del video de avance (la profesora dijo que la del video final es prácticamente igual) y lo que pidió en la sesión del
16 de noviembre:

| Criterio | Qué piden | Cómo se cumple |
|---|---|---|
| Estructura (10) | Todas las secciones: equipo, problema, relevancia, datos, solución, impacto | Equipo y roles (1), problema y pregunta (2), relevancia (3), esquema problema-datos-técnica-métrica-decisión (4), datos (5 a 7), enfoque y resultados (8 y 9), valor (10), monitoreo y cronograma (11), entregables, presupuesto, riesgos y conclusión (12) |
| Calidad de la información (35) | Claridad y coherencia; una historia de consultores para un ejecutivo, sin explicar modelos ni métricas técnicas | Se habla de insolvencias capturadas, alertas por insolvencia, deuda anticipada, VPN y meses de recuperación; no se mencionan el AUC, la "fuga" ni las guías. Todas las cifras son las del documento final |
| Apoyos visuales (20) | En el video de avance se perdieron 6 puntos: pidieron un esquema que conecte problema, datos, técnicas y métricas, e íconos y gráficas en la sección de datos | Esquema de la diapositiva 4; íconos y gráficas en 5, 6 y 7; gráficas de resultados (9), línea de tiempo (11) y tarjetas con íconos (12) |
| Calidad del video (10) | Se perdió 1 punto por variaciones de volumen y ruido | Ver "Cómo grabar" |
| Duración (5) | 5 minutos ± 5 segundos | La narración dura unos 4:40 a ritmo normal; la diapositiva 13 queda en pantalla hasta completar 5:00 |

## Cómo grabar (para no perder puntos de calidad)

1. Grabar en Zoom o Teams compartiendo la presentación en modo presentación, con la cámara de quien habla encendida.
2. Todos con audífonos con micrófono, en un cuarto en silencio; antes de empezar, una prueba de 10 segundos de cada uno para
   igualar el volumen.
3. Leer el guion en voz natural, sin correr: unas 145 palabras por minuto. Ensayar una vez con cronómetro; si pasa de 5:05,
   quitar la última frase de la diapositiva 10 ("Es rentable aunque se atienda solo el 14 % de las alertas"); si queda por
   debajo de 4:55, dejar más tiempo en pantalla la diapositiva 13.
4. Al editar, normalizar el volumen de todo el audio y cortar los silencios del inicio y del final para que el video dure
   exactamente 5:00.
5. No usar voces ni videos generados con IA (la profesora lo pidió: evalúan la comunicación del equipo).
6. Un integrante sube el video en Coursera ("Video de presentación del anteproyecto", con "Enviar para el equipo") y lo publica
   en el Padlet del curso con su cuenta Uniandes.

## Diálogo por diapositiva

Los tiempos son de referencia a 145 palabras por minuto.

### Diapositiva 1 (0:00 – 0:23)

**Persona 1:** Hola, somos el grupo 26. Soy [nombre], líder del proyecto.

**Persona 2:** Soy [nombre], responsable de los datos.

**Persona 3:** Soy [nombre], de modelación y validación.

**Persona 4:** Y yo soy [nombre], de beneficios y documentación.

**Persona 1:** Les presentamos nuestra alerta temprana de insolvencia para la cadena inmobiliaria.

### Diapositiva 2 (0:23 – 0:43)

**Persona 1:** Los bancos le prestan a toda la cadena inmobiliaria: proveedores de la obra, constructoras, inmobiliarias y compradores de vivienda. Hoy detectan el deterioro cuando ya hay mora o insolvencia, y casi no queda margen. Entonces, ¿cómo priorizar la revisión de la cartera para actuar un año antes?

### Diapositiva 3 (0:43 – 1:02)

**Persona 1:** Y el tema es urgente: la cartera comercial suma 414 billones de pesos y el 5,2 % ya tiene dificultades serias de pago. Cada año entre 41 y 76 empresas de la cadena entran en insolvencia, y la venta de vivienda nueva cayó un tercio.

### Diapositiva 4 (1:02 – 1:21)

**Persona 1:** Este esquema resume la propuesta: un problema, la insolvencia detectada tarde; datos públicos; un modelo que estima la probabilidad de insolvencia a un año; una métrica, cuántas insolvencias captura y cuántas alertas cuesta; y una decisión: el comité revisa el 10 % más riesgoso.

### Diapositiva 5 (1:21 – 1:44)

**Persona 2:** Usamos tres fuentes públicas de la Superintendencia de Sociedades: los estados financieros, que dan las variables; 41 cortes de procesos de insolvencia, que dan el evento; y la carátula, que da el sector. Primer hallazgo: solo una de cada tres empresas en insolvencia reporta estados financieros, así que el modelo cubre a quienes reportan.

### Diapositiva 6 (1:44 – 2:06)

**Persona 2:** Dos hallazgos cambiaron cómo contamos una insolvencia. La base solo publica procesos vigentes: al unir los 41 cortes recuperamos 2.633 empresas. Y el año que registra la base es el del acuerdo, no el de la admisión; por eso usamos la fecha de admisión, y quedan 396 eventos bien fechados.

### Diapositiva 7 (2:06 – 2:25)

**Persona 2:** Con los datos limpios, las empresas que caen ya se ven distintas un año antes: deben más, tienen menos efectivo y pierden dinero. Y el riesgo se concentra en las obras civiles y en los proveedores de la obra, mucho más que en las inmobiliarias.

### Diapositiva 8 (2:25 – 2:47)

**Persona 3:** El enfoque es predictivo, y lo probamos como lo usaría el banco: cada año, de 2020 a 2024, el modelo aprende solo con los años anteriores. Comparamos árboles potenciados, que explican cada alerta, con una regresión logística y con tres referencias, como la regla de endeudamiento que se usa hoy.

### Diapositiva 9 (2:47 – 3:10)

**Persona 3:** Revisando el mismo 10 % de la cartera, el modelo anticipa el 56,5 % de las insolvencias del año siguiente, casi el doble del 31 % de la regla actual. Además anticipa el 83 % de la deuda de las empresas que caen, con unas 30 alertas por insolvencia en lugar de 55.

### Diapositiva 10 (3:10 – 3:37)

**Persona 4:** Cada alerta dispara una decisión: en el nivel alto, revisión extraordinaria, garantías o congelar cupos; en el medio, seguimiento reforzado. Para un banco con el 12 % de la cartera de la cadena, esto vale 4.711 millones en cinco años, 3,3 pesos por cada peso de costo, y se recupera en 15 meses. Es rentable aunque se atienda solo el 14 % de las alertas.

### Diapositiva 11 (3:37 – 4:02)

**Persona 3:** Cada año vigilamos la captura con una carta de control, la estabilidad de los puntajes y la calidad de los datos, y se reentrena si salen de los límites. El plan es construirlo en ocho semanas desde enero de 2027 e implementarlo de forma gradual: primero en paralelo y luego en un piloto con grupo de control.

### Diapositiva 12 (4:02 – 4:41)

**Persona 4:** ¿Qué entregamos? Una lista de vigilancia anual, una ficha que explica cada alerta y los manuales para replicarlo con datos internos. Construirlo no tiene desembolso: son 320 horas del equipo; implementarlo en el banco cuesta 380 millones y 150 al año. El mayor riesgo es que el comité no actúe; por eso capacitamos a los usuarios y medimos con el piloto.

**Persona 1:** En resumen: con datos públicos y revisando el mismo 10 % de la cartera, el banco anticiparía más de la mitad de las insolvencias con un año de aviso. Muchas gracias.

### Diapositiva 13 (4:41 – 5:00)

*No se narra. Se deja en pantalla hasta completar exactamente 5:00 (la rúbrica pide 5 minutos ± 5 segundos).*
