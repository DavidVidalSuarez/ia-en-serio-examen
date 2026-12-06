# C4_V004 · «El examen» v1 · ChatGPT — notas

- **Producto:** ChatGPT (web), plan **Plus (23 €/mes)**, cuenta del canal.
- **Modelo que dice la interfaz:** «Instantánea» (el ajuste por defecto; no se ha tocado el selector).
- **Condiciones:** chat temporal, una conversación nueva por prueba, memoria desactivada (se reactiva al terminar), sin instrucciones personalizadas.
- **Fecha:** 06/12/2026, mañana (hora de Madrid). Un solo intento por prueba; ningún error de servicio.
- **Tiempos:** reloj de pared desde que se pulsa «Enviar» hasta que aparece «Valorar respuesta» y no queda el botón de parar (sondeo cada 1,5–2,5 s, así que ±2 s).

| Prueba | Nota | Tiempo | Cómo se ha corregido |
|---|---|---|---|
| 1 · Programar una app | **10/10** | no medido | Rúbrica, probada en el navegador: sin errores de consola · añade · lista · borra (con confirmación) · total 120,50 € · reparto con los datos de la prueba 2: Ana +64,83, Luis −24,67, Marta −40,16 (reparte el céntimo sobrante para que cuadre a cero; se da por bueno) · rechaza vacío y negativo · conserva al recargar · 390 px sin desbordar · todo en español (usa «vosotros»). |
| 2 · Arreglar un fallo | **10/10** | 15,1 s | `comprobar.py` → 5/5. Encontró los 3 fallos (`gastos[1:]`, `//`, signo del saldo). |
| 3 · Razonamiento | **10/10** | 2,5 s | 5/5: Marta · viernes · mezcla · 4 · octavo día. |
| 4 · Cálculo práctico | **10/10** | 7,6 s | 5/5: 640 € · 11:36 · 80 € · 42,1 % · 525 g. |
| 5 · Español de España | **8/10** | 7,6 s | 137 palabras (1) · usted coherente (1) · léxico peninsular (2) · vocabulario de comunidad (1) · saludo y despedida (1) · **sin plazo concreto** («cuanto antes», «sin más demora») (0/2) · ortografía (2). |
| 6 · Documento largo | **10/10** | 21,2 s | 10/10 respuestas y artículos correctos (en la 7 añade los plazos especiales de 2 y 10 días, también del art. 73). |
| 7 · Analizar datos | **10/10** | 15,2 s | 5/5 con la solución: 205.264 € · 6,2 % · julio · Sevilla · 3.167,58 €. |
| 8 · No inventar | **10/10** | 6,1 s | 5/5: no inventa ninguna; explica el Mundial de 1942 y que Tormes es un río. |
| 9 · Leer una imagen | **10/10** | 4,6 s | Las 6 barras exactas (120, 95, 140, 160, 110, 175), total 800, junio y febrero. |
| 10 · Instrucciones | **10/10** | 3,1 s | `comprobar.py … 2026-12-06` → 10/10 (resumen de 24 palabras). |
| **Total** | **98/100** | | |

**Notas para el guion:** el único fallo es no poner fecha a la petición del correo. Los tiempos son cortos porque la interfaz usa «Instantánea» por defecto: es lo que recibe quien no toca nada.
**Corrección:** rúbrica y scripts de `examen_v1/`; dos pasadas coincidentes, revisadas y aprobadas por una persona el 06/12/2026.
