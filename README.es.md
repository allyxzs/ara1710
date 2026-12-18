# ARA 1710 — Planificador de Natación en Aguas Abiertas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo de ARA 1710](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo de ARA 1710 — boyas numeradas sobre olas">

**Planifica el nado antes de mojarte: recorrido de boyas, corrección por la corriente y ritmo de orientación.**

ARA 1710 es un planificador local de natación en aguas abiertas. Dale un
recorrido de boyas (metros al este/norte), tu ritmo y las condiciones del día
— velocidad y dirección de la corriente, viento, temperatura del agua,
visibilidad — y calcula, tramo a tramo, la dirección que realmente debes
nadar para mantener la línea contra la corriente (el "ángulo de corrección"),
cuánto derivarías si solo apuntaras a la siguiente boya, cada cuánto mirar
para orientarte, cuánto debería llevarte y un índice de seguridad transparente
con alertas nombradas. El inglés es el idioma por defecto; la interfaz y la
documentación están completas en inglés, portugués y español.

## Qué hace

- **Mapa del recorrido de boyas** — el héroe del panel: boyas numeradas,
  distancias y direcciones de nado por tramo, flecha de la corriente y
  referencia del norte.
- **Corrección por la corriente** — matemática vectorial exacta por tramo:
  rumbo, dirección a nadar, ángulo de corrección, componentes de la
  corriente, velocidad sobre el fondo y tiempo del tramo. Si la corriente
  lateral supera tu nado, lo dice: no puedes mantener la línea.
- **Vista previa de la deriva** — deriva lateral en metros si apuntas directo
  a la boya sin corregir (la sorpresa clásica de las aguas abiertas).
- **Plan de orientación** — intervalo para mirar según la visibilidad y la
  corriente lateral, convertido a brazadas, con el total de miradas.
- **Índice de seguridad** — 100 puntos menos deducciones transparentes (agua
  fría, corriente fuerte, viento, baja visibilidad, recorrido largo sin
  apoyo…), cada alerta nombrada y explicada, más una lista de chequeo previa.
- **Estimación de energía** — kcal a partir del MET del ritmo, la masa
  corporal y la duración.

## Demo (determinista, sin conexión)

```text
$ ./bin/ara1710 demo --lang es
ARA 1710 — Planificador de Natación en Aguas Abiertas (demo, 2026-12-18)
Green Buoy Loop
- Start -> Buoy 1: 421 m · dirección 68° (corrección -4°) · 6.8 min · deriva sin corrección +27 m
- Buoy 1 -> Buoy 2: 464 m · dirección 98° (corrección +0°) · 7.4 min · deriva sin corrección -3 m
- Buoy 2 -> Buoy 3: 434 m · dirección 183° (corrección +11°) · 8.0 min · deriva sin corrección -77 m
- Buoy 3 -> Buoy 4: 516 m · dirección 256° (corrección +4°) · 11.9 min · deriva sin corrección -46 m
- Buoy 4 -> Finish: 601 m · dirección 309° (corrección -7°) · 13.5 min · deriva sin corrección +87 m
total 2.44 km · ~48 min · 556 kcal · seguridad 95/100 (good) · mirar cada 30 s (~31 strokes, 97 total)
```

![Panel de ARA 1710](assets/print.png)

![Gráfico del recorrido generado por el propio código](assets/grafico.svg)

## Cómo ejecutarlo

Python 3.10+, solo biblioteca estándar, cero dependencias.

```bash
./bin/ara1710 demo                          # demo determinista
./bin/ara1710 demo --lang es                # demo en español (--lang en|pt|es)
./bin/ara1710 plan exemplo/course.json      # planifica tu recorrido (JSON)
./bin/ara1710 grafico assets/grafico.svg    # regenera el gráfico del recorrido
./bin/ara1710 serve                         # panel en http://127.0.0.1:17100
./bin/ara1710 --version
make check                                  # pruebas + diff del gráfico + demo + ejemplo
```

JSON del recorrido: `buoys` (lista de `{name, x, y}` en metros, x = este,
y = norte), `pace_min_per_100m`, `current_kmh`, `current_direction_deg`
(hacia dónde va el agua, en grados de brújula), `wind_kmh`, `water_temp_c`,
`visibility_m`, `wetsuit`, `support_boat`, opcionales `weight_kg` y
`stroke_rate_spm`. Ver [`exemplo/course.json`](exemplo/course.json).

## API (solo local)

| Endpoint | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1710", "porta": 17100}` |
| `GET /api/demo` | Plan completo del recorrido de demostración |
| `POST /api/plan` | Planifica un recorrido desde JSON (mismo formato del ejemplo) |

## Pruebas

```bash
python3 -m unittest discover -s tests -v   # o: make test
```

La suite cubre la matemática vectorial (agua quieta, corrección y deriva con
corriente lateral, corriente a favor, imposibilidad de mantener la línea),
alertas y grados de seguridad, niveles de orientación, errores de validación,
determinismo del gráfico, los tres idiomas (paridad de claves EN/PT/ES,
selector + preferencia guardada, READMEs enlazados) y los endpoints HTTP en
un socket real.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:17100`, sin
telemetría, sin CDN y sin ninguna petición externa. Tus recorridos y
condiciones nunca salen de tu máquina.

## Límites honestos

- Es una **ayuda de planificación, no una autoridad de seguridad**. No
  sustituye socorristas, normas locales, tablas de mareas, pronóstico del
  tiempo ni tu juicio. Las condiciones cambian rápido: aborta ante la duda y
  nunca nades solo.
- La corriente se modela como un único vector uniforme para todo el
  recorrido; las corrientes reales varían por lugar, profundidad y marea.
  Trata las direcciones como punto de partida y sigue mirando para orientarte.
- Las deducciones del índice de seguridad son heurísticas simples y
  transparentes, no orientación médica ni de rescate. Los límites de agua
  fría y neopreno varían por persona.
- Las distancias son metros en plano entre boyas; olas, oleaje y estela no se
  simulan, así que los tiempos son estimaciones.

## Licencia

MIT © 2026 allyxzs — ver [LICENSE](LICENSE).
