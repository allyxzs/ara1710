# ARA 1710 — Planejador de Natação em Águas Abertas

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo do ARA 1710](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo do ARA 1710 — boias numeradas sobre ondas">

**Planeje o nado antes de entrar na água: percurso de boias, correção pela correnteza e ritmo de orientação.**

O ARA 1710 é um planejador local de natação em águas abertas. Informe um
percurso de boias (metros para leste/norte), seu ritmo e as condições do dia —
velocidade e direção da correnteza, vento, temperatura da água, visibilidade —
e ele calcula, trecho a trecho, a direção que você realmente precisa nadar
para segurar a linha contra a correnteza (o "ângulo de correção"), quanto você
derivaria se apenas mirasse na próxima boia, com que frequência olhar para se
orientar, quanto tempo deve levar e um índice de segurança transparente, com
alertas nomeados. O inglês é o idioma padrão; a interface e a documentação são
completas em inglês, português e espanhol.

## O que ele faz

- **Mapa do percurso de boias** — o herói do painel: boias numeradas,
  distâncias e direções de nado por trecho, seta da correnteza e referência
  do norte.
- **Correção pela correnteza** — matemática vetorial exata por trecho: rumo,
  direção a nadar, ângulo de correção, componentes da correnteza, velocidade
  sobre o fundo e tempo do trecho. Se a correnteza lateral vencer seu nado,
  ele avisa: não dá para segurar a linha.
- **Prévia da deriva** — deriva lateral em metros se você mirar direto na boia
  sem corrigir (a surpresa clássica das águas abertas).
- **Plano de orientação** — intervalo para olhar a partir da visibilidade e da
  correnteza lateral, convertido em braçadas, com o total de olhadas.
- **Índice de segurança** — 100 pontos menos deduções transparentes (água fria,
  correnteza forte, vento, baixa visibilidade, percurso longo sem apoio…),
  cada alerta nomeado e explicado, mais uma lista de checagem pré-nado.
- **Estimativa de energia** — kcal a partir do MET do ritmo, da massa corporal
  e da duração.

## Demo (determinística, offline)

```text
$ ./bin/ara1710 demo --lang pt
ARA 1710 — Planejador de Natação em Águas Abertas (demo, 2026-12-18)
Green Buoy Loop
- Start -> Buoy 1: 421 m · direção 68° (correção -4°) · 6.8 min · deriva sem correção +27 m
- Buoy 1 -> Buoy 2: 464 m · direção 98° (correção +0°) · 7.4 min · deriva sem correção -3 m
- Buoy 2 -> Buoy 3: 434 m · direção 183° (correção +11°) · 8.0 min · deriva sem correção -77 m
- Buoy 3 -> Buoy 4: 516 m · direção 256° (correção +4°) · 11.9 min · deriva sem correção -46 m
- Buoy 4 -> Finish: 601 m · direção 309° (correção -7°) · 13.5 min · deriva sem correção +87 m
total 2.44 km · ~48 min · 556 kcal · segurança 95/100 (good) · olhar a cada 30 s (~31 strokes, 97 total)
```

![Painel do ARA 1710](assets/print.png)

![Gráfico do percurso gerado pelo próprio código](assets/grafico.svg)

## Como rodar

Python 3.10+, só biblioteca padrão, zero dependências.

```bash
./bin/ara1710 demo                          # demo determinística
./bin/ara1710 demo --lang pt                # demo em português (--lang en|pt|es)
./bin/ara1710 plan exemplo/course.json      # planeje seu percurso (JSON)
./bin/ara1710 grafico assets/grafico.svg    # regenera o gráfico do percurso
./bin/ara1710 serve                         # painel em http://127.0.0.1:17100
./bin/ara1710 --version
make check                                  # testes + diff do gráfico + demo + exemplo
```

JSON do percurso: `buoys` (lista de `{name, x, y}` em metros, x = leste,
y = norte), `pace_min_per_100m`, `current_kmh`, `current_direction_deg` (para
onde a água vai, em graus de bússola), `wind_kmh`, `water_temp_c`,
`visibility_m`, `wetsuit`, `support_boat`, opcionais `weight_kg` e
`stroke_rate_spm`. Veja [`exemplo/course.json`](exemplo/course.json).

## API (só local)

| Endpoint | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1710", "porta": 17100}` |
| `GET /api/demo` | Plano completo do percurso de demonstração |
| `POST /api/plan` | Planeja um percurso a partir de JSON (mesmo formato do exemplo) |

## Testes

```bash
python3 -m unittest discover -s tests -v   # ou: make test
```

A suíte cobre a matemática vetorial (água parada, correção e deriva com
correnteza lateral, correnteza a favor, impossibilidade de segurar a linha),
alertas e graus de segurança, faixas de orientação, erros de validação,
determinismo do gráfico, os três idiomas (paridade de chaves EN/PT/ES, seletor
+ preferência salva, READMEs interligados) e os endpoints HTTP em socket real.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:17100`, sem
telemetria, sem CDN e sem nenhuma requisição externa. Seus percursos e
condições nunca saem da sua máquina.

## Limites honestos

- É uma **ajuda de planejamento, não uma autoridade de segurança**. Não
  substitui salva-vidas, regras locais, tábuas de maré, previsão do tempo nem
  seu julgamento. As condições mudam rápido — aborte se houver dúvida e nunca
  nade sozinho.
- A correnteza é modelada como um único vetor uniforme para todo o percurso;
  correntes reais variam por lugar, profundidade e maré. Trate as direções
  como ponto de partida e continue olhando para se orientar.
- As deduções do índice de segurança são heurísticas simples e transparentes,
  não orientação médica ou de resgate. Limites de água fria e neoprene variam
  por pessoa.
- As distâncias são metros em plano entre boias; ondas, marola e esteira não
  são simulados, então os tempos são estimativas.

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
