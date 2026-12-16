# ARA 162 — Documentos Profissionais

![Demonstração do ARA 162](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="Logo: documento de vidro com checklist neon azul">

**Currículo, e-mails e apresentações claras — analisados na sua máquina, sem enviar texto para nuvem nenhuma.**

O ARA 162 lê o seu documento (e-mail, currículo ou roteiro de apresentação),
mede legibilidade e tamanho, confere um checklist prático do tipo e devolve
uma nota com sugestões acionáveis. É uma ferramenta local e determinística
em Python (só biblioteca padrão): cole, analise, ajuste — nada sai daqui.

## O que ele faz

- **Checklist por tipo** — e-mail (assunto, saudação, objetivo no início,
  chamada para ação, despedida, tamanho), currículo (contato, experiência,
  verbos de ação, resultados com números, habilidades, uma página) e
  apresentação (abertura, agenda, exemplo, próximo passo).
- **Legibilidade aproximada** — índice de Flesch adaptado ao português,
  média de palavras por frase, frases longas demais e tempo de leitura.
- **Nota transparente** — 70% checklist + 30% legibilidade, com a dica de
  correção de cada item não cumprido.
- **Modelos prontos** — esqueletos de e-mail, currículo e apresentação
  para preencher (`modelo email "tema"`).
- **Interface web escura premium** — documento de vidro azul-cinza como
  herói, pílulas por tipo, nota grande e checklist neon azul.

## Demonstração (valores conferidos)

A demo embutida analisa um e-mail e um currículo fictícios fixos
(referência 2026-12-16, simulação local):

```console
$ ./bin/ara162 demo
```

Resultado: o e-mail "Proposta de piloto — decisão até sexta" tira
**nota 88** (checklist **6/6**, 80 palavras, legibilidade 61) e o currículo
"Ana Ribeiro — Analista de Dados" tira **nota 84** (checklist **7/7**,
127 palavras, legibilidade 47).

![Interface: documento de vidro com checklist neon azul](assets/print.png)

![Gráfico da demo](assets/grafico.svg)

## Como rodar

Pré-requisito: Python 3.10+. Sem dependências externas.

```bash
./bin/ara162 demo                              # demonstração offline
./bin/ara162 analisar exemplo/documento.json   # nota + checklist do seu documento
./bin/ara162 modelo curriculo "Analista de Dados"
./bin/ara162 grafico                           # regenera assets/grafico.svg
./bin/ara162 serve                             # http://127.0.0.1:1620
./bin/ara162 --version
```

O arquivo de entrada é um JSON simples: `{"tipo": "email", "titulo": "...",
"texto": "..."}` (tipos: `email`, `curriculo`, `apresentacao`).

## Interface web

`./bin/ara162 serve` sobe o painel em **http://127.0.0.1:1620** (somente
local): escolha o tipo nas pílulas, cole o texto no documento de vidro e
clique em **Analisar documento** — nota, métricas e checklist aparecem ao
lado, com a dica de cada item que falta.

## API JSON (local)

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara162", "porta": 1620}` |
| `GET /api/demo` | resultado da demonstração determinística |
| `POST /api/analisar` | corpo `{tipo, titulo, texto}` → nota, checklist, métricas, sugestões |

## Testes

```bash
make check   # testes + gráfico byte a byte + demo + exemplo
```

17 testes cobrem núcleo (checklists, legibilidade, modelos, erros),
determinismo da demo/gráfico e o servidor (health, página, demo, POST
válido e inválido).

## Privacidade e limites

- Tudo roda em `127.0.0.1`, sem rede externa, sem CDN, sem telemetria.
- A legibilidade é uma **estimativa estatística**, não um julgamento de
  qualidade: texto técnico pode pontuar baixo e estar ótimo para o público.
- O checklist é um guia prático, não uma regra de etiqueta universal —
  adapte ao contexto e à pessoa que vai ler.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
