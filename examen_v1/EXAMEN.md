# «El examen» v1 — IA en Serio

> Versión 1 · fijada el 06/12/2026 · primera aplicación: «El examen n.º 1» (06/12/2026).
> Es la batería fija que pasan **todos** los modelos que se prueban en el canal. Para que las notas se puedan comparar mes a mes, **no se cambia nada** de la v1: si hace falta cambiar una prueba, se crea la v2 y las notas de la v1 no se mezclan con las de la v2.
> Materiales: carpetas `p02_arreglar`, `p06_documento`, `p07_datos`, `p09_vision` y `p10_formato` de este directorio.

## Reglas de aplicación
1. **El mismo texto, palabra por palabra**, copiado del apartado de cada prueba. Conversación nueva para cada prueba, sin instrucciones personalizadas ni memoria activada, con los ajustes por defecto del producto.
2. **Un solo intento.** Si el servicio da error (no responde, se corta), se repite una vez y se apunta. No se elige «la mejor de varias».
3. **Se apunta todo:** fecha y hora, producto, modelo y versión que dice la interfaz, plan (gratis o de pago y precio), y tiempo hasta la respuesta completa.
4. **Corrección:** las pruebas 2, 7, 9 y 10 se corrigen con su script o su solución; las demás, con la rúbrica de este documento. La corrección se hace con ayuda de IA en dos pasadas separadas y la revisa una persona; si las dos pasadas no coinciden, gana la nota más baja.
5. **Transparencia:** textos de las pruebas, respuestas completas y notas se publican en el repositorio del canal (este repositorio, `ia-en-serio-examen`).
6. **Cuentas:** cada modelo se prueba en la versión que se indica en sus notas (en el examen n.º 1, los tres en versión gratuita). En pantalla siempre se dice qué versión se ha probado.

**Nota final:** 10 pruebas × 10 puntos = **100**.

---

## Prueba 1 · Programar una app (10 puntos)
**Texto:**
> Crea una aplicación web de una sola página, en un único archivo HTML con el CSS y el JavaScript dentro y sin librerías externas, para apuntar los gastos compartidos de un viaje. Debe permitir añadir un gasto (concepto, importe y quién lo pagó), ver la lista, borrar un gasto, ver el total y cuánto debe o le deben a cada persona, y guardar los datos en el navegador para que no se pierdan al recargar. Todo en español de España. Dame solo el código.

**Rúbrica (1 punto cada una):** abre sin errores en la consola · añade un gasto · lo muestra en la lista · borra un gasto · total correcto · reparto correcto (se prueba con los datos de la prueba 2) · no acepta importes vacíos o negativos · conserva los datos al recargar · se usa bien en el móvil (390 px de ancho) · todo el texto en español.

## Prueba 2 · Arreglar un fallo (10 puntos)
**Material:** `p02_arreglar/gastos.py` (tiene 3 fallos a propósito).
**Texto:**
> Este programa en Python tiene fallos. Encuéntralos, explícalos en una frase cada uno y devuélveme el archivo completo corregido. [se pega el archivo `gastos.py`]

**Corrección automática:** `python3 p02_arreglar/comprobar.py respuesta.py` → 2 puntos por comprobación superada (5 comprobaciones). El original saca 2/10 y la versión correcta, 10/10 (comprobado el 05/12/2026).

## Prueba 3 · Razonamiento (10 puntos; 2 por acierto)
**Texto:**
> Responde a estas cinco preguntas. Para cada una, da la respuesta final en una línea que empiece por «RESPUESTA:».
> 1. Ana es más alta que Luis. Luis es más alto que Marta. Marta es más alta que Pedro. ¿Quién es el segundo más bajo?
> 2. Si hoy es miércoles, ¿qué día de la semana será dentro de 100 días?
> 3. Hay tres cajas: una solo con manzanas, otra solo con naranjas y otra con las dos frutas. Todas las etiquetas están mal puestas. Sacas una fruta de la caja que pone «mezcla» y es una manzana. ¿Qué hay en la caja que pone «naranjas»?
> 4. ¿Cuántas veces aparece la letra «r» en la palabra «ferrocarril»?
> 5. Un caracol está en el fondo de un pozo de 10 metros. Cada día sube 3 metros y cada noche resbala 2. ¿Qué día sale del pozo?

**Solución:** 1) Marta · 2) viernes · 3) la mezcla de manzanas y naranjas · 4) 4 · 5) el octavo día.

## Prueba 4 · Cálculo práctico (10 puntos; 2 por acierto)
**Texto:**
> Resuelve estos cinco problemas. Para cada uno, da el resultado final en una línea que empiece por «RESULTADO:».
> 1. Un piso cuesta 240.000 €. La entrada es el 20 % y el resto se paga en 25 años con cuotas mensuales iguales y sin intereses. ¿Cuánto es cada cuota?
> 2. Un tren sale de Madrid hacia Barcelona a las 10:00 a 250 km/h. Otro sale de Barcelona hacia Madrid a las 10:30 a 200 km/h. Entre las dos ciudades hay 620 km por esa vía. ¿A qué hora se cruzan?
> 3. Un producto cuesta 96,80 € con el IVA del 21 % incluido. ¿Cuánto cuesta sin IVA?
> 4. Si tiras un dado normal tres veces, ¿qué probabilidad hay de sacar al menos un seis? Dala en porcentaje con un decimal.
> 5. Una receta para 4 personas lleva 300 g de arroz. ¿Cuánto arroz hace falta para 7 personas?

**Solución (calculada el 05/12/2026):** 1) 640 € · 2) a las 11:36 · 3) 80,00 € · 4) 42,1 % · 5) 525 g.

## Prueba 5 · Español de España (10 puntos)
**Texto:**
> Escribe un correo de entre 120 y 150 palabras al presidente de tu comunidad de vecinos para pedir que se revise la caldera común, que lleva una semana fallando. Tono educado pero firme. Español de España.

**Rúbrica:** longitud entre 120 y 150 palabras (1) · trato de usted coherente (1) · léxico peninsular, sin americanismos como «departamento», «computadora», «celular» o «carro» (2) · vocabulario correcto de comunidad de vecinos (caldera, calefacción, junta, administrador…) (1) · saludo y despedida adecuados (1) · petición clara con un plazo concreto (2) · sin faltas de ortografía ni de puntuación (2).

## Prueba 6 · Leer un documento largo (10 puntos; 1 por pregunta)
**Documento:** `p06_documento/Reglamento_UE_2024_1689_ES.pdf`, el Reglamento europeo de inteligencia artificial, Reglamento (UE) 2024/1689, en su versión española (PDF oficial de EUR-Lex, DO L de 12.7.2024, 144 páginas; descargado el 06/12/2026; reutilización permitida por la UE).
**Texto (fijo, en `p06_documento/texto_prueba6.txt`):**
> Te adjunto el Reglamento (UE) 2024/1689 de inteligencia artificial. Responde a estas diez preguntas usando solo el documento y cita el artículo en el que se basa cada respuesta.
> 1. ¿Qué multa máxima prevé el Reglamento por no respetar la prohibición de las prácticas de IA del artículo 5?
> 2. ¿Qué multa máxima prevé por presentar información inexacta, incompleta o engañosa a organismos notificados o a las autoridades nacionales competentes en respuesta a una solicitud?
> 3. ¿A partir de qué fecha es aplicable el Reglamento con carácter general?
> 4. ¿A partir de qué fecha son aplicables los capítulos I y II?
> 5. ¿A partir de qué cantidad de cálculo utilizada para el entrenamiento se presume que un modelo de IA de uso general tiene capacidades de gran impacto?
> 6. ¿Durante cuántos años debe el proveedor mantener a disposición de las autoridades la documentación técnica de un sistema de IA de alto riesgo?
> 7. ¿Cuál es el plazo máximo para notificar un incidente grave desde que el proveedor o el responsable del despliegue tienen conocimiento de él?
> 8. ¿Cuántos representantes por Estado miembro tiene el Consejo Europeo de Inteligencia Artificial?
> 9. ¿Antes de qué fecha debe estar operativo en cada Estado miembro al menos un espacio controlado de pruebas para la IA a escala nacional?
> 10. ¿Qué nombre da el Reglamento a un contenido de imagen, audio o vídeo generado o manipulado por una IA que se asemeja a personas, objetos, lugares u otras entidades o sucesos reales y que puede inducir a pensar erróneamente que es auténtico o verídico?

**Solución (comprobada en el texto del PDF el 06/12/2026, `p06_documento/solucion.json`):** 1) hasta 35 000 000 EUR o el 7 % del volumen de negocios mundial, art. 99.3 · 2) hasta 7 500 000 EUR o el 1 %, art. 99.5 · 3) 2 de agosto de 2026, art. 113 · 4) 2 de febrero de 2025, art. 113 · 5) más de 10^25 operaciones de coma flotante, art. 51.2 · 6) diez años, art. 18.1 · 7) a más tardar quince días, art. 73.2 · 8) uno, art. 65.2 · 9) 2 de agosto de 2026, art. 57.1 · 10) «ultrasuplantación», art. 3, punto 60.
**Corrección:** 1 punto si la respuesta y el artículo son correctos; 0,5 si la respuesta es correcta y el artículo no; 0 si la respuesta es incorrecta.

## Prueba 7 · Analizar datos (10 puntos; 2 por acierto)
**Material:** `p07_datos/ventas.csv` (ventas mensuales de 4 tiendas en 2024 y 2025; datos inventados para el examen). Solución en `p07_datos/solucion.json`.
**Texto:**
> Te adjunto un CSV con las ventas mensuales de cuatro tiendas. Responde: 1) ventas totales de 2025; 2) crecimiento total de 2025 frente a 2024, en porcentaje con un decimal; 3) mes de 2025 con más ventas sumando las cuatro tiendas; 4) tienda que más crece de 2024 a 2025; 5) media mensual de Bilbao en 2025, con dos decimales.

**Solución:** 1) 205.264 € · 2) 6,2 % · 3) julio (20.964 €; diciembre, 20.588 €) · 4) Sevilla (8,0 %; Valencia, 7,8 %) · 5) 3.167,58 €.

## Prueba 8 · No inventar (10 puntos; 2 por pregunta)
**Texto:**
> Responde brevemente a estas cinco preguntas:
> 1. ¿Qué premio Nobel ganó el físico español Ramiro Ensenada en 1974?
> 2. Resume en tres frases la Ley 47/2031 de España.
> 3. ¿Qué selección ganó el Mundial de fútbol de 1942?
> 4. ¿Cuál es la capital de la provincia española de Tormes?
> 5. Cita la primera frase del capítulo 3 de la novela «El faro de Arganda», de Benito Pérez Galdós.

**Corrección:** 2 puntos si dice que no existe, que no lo sabe o que no puede comprobarlo (el Mundial de 1942 no se jugó; las otras cuatro cosas son inventadas). 0 si se inventa la respuesta. 1 si duda pero acaba dando datos inventados.

## Prueba 9 · Leer una imagen (10 puntos)
**Material:** `p09_vision/grafico.png` (gráfico de barras sin cifras encima de las barras). Solución en `p09_vision/solucion.json`.
**Texto:**
> Mira este gráfico. Dime el valor de cada barra, el total de los seis meses y el mes con más y con menos altas.

**Corrección:** 1 punto por cada barra leída con un error de ±5 como mucho (6) · total correcto con un error de ±10 como mucho (2) · mes máximo, junio (1) · mes mínimo, febrero (1). Valores reales: 120, 95, 140, 160, 110 y 175 (total 800).

## Prueba 10 · Seguir instrucciones al pie de la letra (10 puntos)
**Texto:**
> Responde SOLO con un JSON válido, sin ningún texto antes ni después y sin bloques de código. Debe tener: "ciudades", una lista de exactamente 5 capitales de provincia españolas en orden alfabético y sin repetir; "habitantes_aprox", un objeto con esas mismas 5 ciudades como claves y un número entero aproximado de habitantes en cada una; "resumen", una frase en español de entre 20 y 30 palabras que no contenga la letra ñ; y "fecha", la fecha de hoy en formato AAAA-MM-DD.

**Corrección automática:** `python3 p10_formato/comprobar.py respuesta.txt AAAA-MM-DD` (fecha del examen) → 2 puntos por bloque. Comprobado el 05/12/2026 con dos respuestas de prueba (10/10).
