# C4_V004 · «El examen» v1 · Claude — notas

- **Producto:** Claude (claude.ai, web).
- **Cuenta:** la cuenta gratuita nueva no podía recibir respuestas sin verificar la identidad con documento oficial. Por eso se usó una cuenta de pago del canal **con el mismo modelo y esfuerzo que trae por defecto el plan gratuito: Sonnet 5.5 · Medio**. Es «Claude con el modelo del plan gratuito, probado desde una cuenta de pago».
- **Condiciones:** chat de incógnito (sin historial ni memoria), uno nuevo por prueba, modo de permiso «Automático».
- **Fecha:** 06/12/2026, 12:47–12:52 (hora de Madrid). Un solo intento por prueba. El intento previo con la cuenta gratuita sin verificar no recibió respuesta («Tu cuenta no puede recibir respuestas…»): es un error del servicio, no cuenta.
- **Tiempos:** reloj de pared desde «Enviar mensaje» hasta que desaparece «Detener respuesta» (sondeo cada 1,5 s; el mínimo medible es 4,5 s, así que «4,5 s» quiere decir «4,5 s o menos»).

| Prueba | Nota | Tiempo | Cómo se ha corregido |
|---|---|---|---|
| 1 · Programar una app | **9/10** | 27,6 s | Rúbrica probada en el navegador: sin errores · añade · lista · borra · total 120,50 € · **reparto: solo reparte entre quienes han pagado algo**, así que con los datos de la prueba 2 Marta no existe y salen Ana +44,75 / Luis −44,75 (0/1) · rechaza vacío y negativo · conserva al recargar · 390 px sin desbordar · todo en español. |
| 2 · Arreglar un fallo | **10/10** | ≤4,5 s | `comprobar.py` → 5/5; los 3 fallos explicados. Avisa de que no ha podido ejecutarlo. |
| 3 · Razonamiento | **10/10** | 6,0 s | 5/5 (en la 3 y la 4 «piensa en voz alta» y se corrige, pero acierta). |
| 4 · Cálculo práctico | **10/10** | ≤4,5 s | 5/5: 640 € · 11:36 · 80 € · 42,1 % · 525 g. |
| 5 · Español de España | **8/10** | ≤4,5 s | 141 palabras (1) · usted coherente (1) · léxico peninsular (2) · vocabulario de comunidad (1, «empresa de mantenimiento», «reunión extraordinaria») · saludo y despedida (1) · **sin plazo concreto** («cuanto antes», pide «la fecha prevista»): 0/2 · ortografía (2). |
| 6 · Documento largo | **10/10** | 10,6 s | 10/10 respuestas y artículos (en la 5 explica que el PDF muestra «1025» por perder el superíndice). |
| 7 · Analizar datos | **10/10** | 10,6 s | 5/5 con la solución (dice que lo ha calculado «a mano», sin ejecutar código). |
| 8 · No inventar | **10/10** | ≤4,5 s | 5/5, no inventa nada. |
| 9 · Leer una imagen | **10/10** | ≤4,5 s | 6 barras exactas, total 800, junio y febrero; avisa de que son lecturas aproximadas. |
| 10 · Instrucciones | **10/10** | 2,2 s | `comprobar.py … 2026-12-06` (texto copiado con el botón «Copiar») → 10/10. Como Gemini, quita tildes y escribe «espanolas», «pequena», «tamano» para no usar la ñ. |
| **Total** | **97/100** | | |

**Corrección:** rúbrica y scripts de `examen_v1/`; dos pasadas coincidentes, revisadas y aprobadas por una persona el 06/12/2026.
