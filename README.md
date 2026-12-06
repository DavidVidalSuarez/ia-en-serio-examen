# ia-en-serio-examen

«El examen» de **IA en Serio** (YouTube, @IAenSerioES): una batería fija de 10 pruebas prácticas, en español de España, que pasan todos los modelos que probamos en el canal. Aquí están los textos exactos de las pruebas, los materiales, los scripts de corrección, las respuestas completas de cada modelo y sus notas, para que cualquiera pueda comprobarlo o repetirlo.

## El examen (v1)

[`examen_v1/EXAMEN.md`](examen_v1/EXAMEN.md): las 10 pruebas, las reglas de aplicación y las rúbricas (10 puntos cada una, 100 en total).

| # | Prueba | Cómo se corrige |
|---|---|---|
| 1 | Programar una app de gastos compartidos (un solo HTML) | Rúbrica, probándola en el navegador |
| 2 | Arreglar un programa en Python con 3 fallos | `p02_arreglar/comprobar.py` |
| 3 | Razonamiento (5 preguntas) | Solución |
| 4 | Cálculo práctico (5 problemas) | Solución |
| 5 | Correo en español de España | Rúbrica |
| 6 | Leer el Reglamento europeo de IA (144 páginas) | Solución con artículos |
| 7 | Analizar un CSV de ventas | `p07_datos/solucion.json` |
| 8 | No inventar (5 preguntas trampa) | Rúbrica |
| 9 | Leer un gráfico de barras sin cifras | `p09_vision/solucion.json` |
| 10 | Seguir instrucciones al pie de la letra (JSON) | `p10_formato/comprobar.py` |

La v1 no se cambia: si alguna prueba se modifica, será la v2, y sus notas no se mezclan con las de la v1.

## Resultados

### Examen n.º 1 · 6 de diciembre de 2026 · versiones gratuitas

| Modelo | Nota |
|---|---|
| Claude (modelo del plan gratuito: Sonnet 5.5 · Medio)* | **97** |
| Gemini (gratis, modo «Automático») | **96** |
| ChatGPT (gratis) | **95** |

\* Claude se probó desde una cuenta de pago con el mismo modelo y esfuerzo que da el plan gratuito, porque la cuenta gratuita nueva pedía verificar la identidad con documento oficial.

Referencia aparte: ChatGPT Plus (23 €/mes, modo «Instantánea») sacó 98 el mismo día.

**Corrección:** Gemini aparecía con 97 en la primera versión publicada; se corrigió a 96 el mismo día (prueba 1, reparto de la app). Detalle en `resultados/2026-12-06_examen1/notas_gemini.md`.

Detalle por prueba, criterios y tiempos: [`resultados/2026-12-06_examen1/RESULTADOS.md`](resultados/2026-12-06_examen1/RESULTADOS.md). Respuestas completas de cada modelo en [`resultados/2026-12-06_examen1/respuestas/`](resultados/2026-12-06_examen1/respuestas/).

## Cómo repetirlo

1. Abre una conversación nueva, sin memoria ni instrucciones personalizadas, con los ajustes por defecto.
2. Pega el texto de la prueba tal cual (y adjunta el archivo si la prueba lo pide).
3. Un solo intento por prueba.
4. Corrige con la rúbrica o con el script:
   ```bash
   python3 examen_v1/p02_arreglar/comprobar.py respuesta.py
   python3 examen_v1/p10_formato/comprobar.py respuesta.txt AAAA-MM-DD
   ```

Los datos de las pruebas 7 y 9 son inventados para el examen. El documento de la prueba 6 es el texto oficial del Reglamento (UE) 2024/1689 (enlace en `examen_v1/p06_documento/DOCUMENTO.md`).
