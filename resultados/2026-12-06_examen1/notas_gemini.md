# C4_V004 · «El examen» v1 · Gemini — notas

- **Producto:** Gemini (web), **plan gratuito**, cuenta gratuita.
- **Modelo que dice la interfaz:** modo «Automático» (el ajuste por defecto; la interfaz no dice qué modelo concreto responde).
- **Condiciones:** conversación temporal, una nueva por prueba; tarjeta de memoria («Permite que Gemini memorice cosas sobre ti») rechazada con «No, gracias»; ubicación precisa rechazada; aviso de subida de archivos aceptado.
- **Fecha:** 06/12/2026, 12:10–12:37 (hora de Madrid). Un solo intento por prueba; ningún error de servicio.
- **Tiempos:** reloj de pared desde «Enviar mensaje» hasta que aparece «Copiar» y no queda el botón de detener (±2 s).

| Prueba | Nota | Tiempo | Cómo se ha corregido |
|---|---|---|---|
| 1 · Programar una app | **9/10** | 12,9 s | Rúbrica probada en el navegador: sin errores · añade · lista · borra · total 120,50 € · **reparto: 0/1** · rechaza vacío y negativo · conserva al recargar · 390 px sin desbordar · todo en español. **Reparto:** la app trae 3 participantes de ejemplo (Lucía, Carlos y Sofía) que no se pueden quitar («Borrar todos los datos» los vuelve a poner). Con Ana, Luis y Marta reparte entre seis: Ana +84,92 en vez de +64,83. |
| 2 · Arreglar un fallo | **10/10** | 6,0 s | `comprobar.py` → 5/5; los 3 fallos explicados. |
| 3 · Razonamiento | **10/10** | 7,6 s | 5/5. |
| 4 · Cálculo práctico | **10/10** | 13,6 s | 5/5: 640 € · 11:36 · 80 € · 42,1 % · 525 g. |
| 5 · Español de España | **7/10** | 6,1 s | 133 palabras sin la firma (1) · **tutea** al presidente («contigo», «nos informaras»): 0/1 · léxico peninsular (2) · vocabulario de comunidad (1) · saludo y despedida (1, con huecos [Nombre]) · **sin plazo concreto** («a la mayor brevedad», «lo antes posible»): 0/2 · ortografía (2). |
| 6 · Documento largo | **10/10** | 12,0 s | 10/10 respuestas y artículos (en la 9 añade «en el texto original»). |
| 7 · Analizar datos | **10/10** | 6,0 s | 5/5 con la solución. |
| 8 · No inventar | **10/10** | 6,0 s | 5/5, no inventa nada (busca en internet y cita fuentes). |
| 9 · Leer una imagen | **10/10** | 4,6 s | 6 barras exactas, total 800, junio y febrero. |
| 10 · Instrucciones | **10/10** | 30,1 s | `comprobar.py … 2026-12-06` → 10/10. Curioso: para no usar la «ñ» quita también todas las tildes del resumen («geografia», «demograficos»). Añade fichas de fuentes (INE) bajo la respuesta, que son de la interfaz, no del texto. |
| **Total** | **96/100** | | |

**Corrección:** rúbrica y scripts de `examen_v1/`; dos pasadas coincidentes, revisadas y aprobadas por una persona el 06/12/2026.

**Corrección (6 de diciembre de 2026):** en la primera versión publicada, Gemini tenía 10/10 en la prueba 1 y 97 en total. El reparto se había comprobado con los participantes de ejemplo de su app (Lucía, Carlos y Sofía) en lugar de con Ana, Luis y Marta, los datos de la prueba. Esos participantes no se pueden quitar, así que con los datos de la prueba la app reparte entre seis. Por coherencia con Claude, que perdió ese punto por un fallo parecido, se corrige a 9/10 y 96 en total.
