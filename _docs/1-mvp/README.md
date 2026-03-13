# Onda 1 — MVP

## Status atual

Baseline técnico inicial implementado com:

- runtime Python 3.11+ executável;
- `Containerfile` para build da imagem;
- `compose.yaml` para execução padronizada com `.env` e volume persistente;
- `Makefile` com alvos operacionais básicos;
- persistência local em SQLite e artefatos de bootstrap.

## Escopo já entregue

- Estrutura inicial em `src/` com runtime, orquestrador, skills, integrações e storage.
- Inicialização automática de `data/updaily.db`.
- Geração de `briefing.md` e `execution-trace.json` em `data/outputs/YYYY-MM-DD/`.
- Registro do plano de especialistas em modo stub.

## Próximas fatias

- Curadoria real com LiteLLM.
- Geração de áudio via TTS.
- Dispatch efetivo para Telegram.
- Deduplicação funcional sobre itens ingeridos.
