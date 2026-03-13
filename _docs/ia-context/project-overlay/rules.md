# UpDaily — Regras Específicas

## 1) Convenções normativas (MUST / SHOULD / MAY)

- **MUST**: obrigatório, sem exceção.
- **SHOULD**: recomendado forte; só desviar com justificativa explícita.
- **MAY**: opcional.

## 2) Fontes canônicas e precedência no projeto

1. Código-fonte atual (verdade operacional)
2. `_docs/ARCHITECTURE.md`
3. `README.md`
4. `_docs/ia-context/core/rules.md`
5. `_docs/ia-context/project-overlay/rules.md`
6. `_docs/ia-context/project-overlay/context.md`
7. `_docs/ia-context/core/workflow.md`
8. `_docs/ia-context/project-overlay/workflow-overrides.md`
9. `_docs/ia-context/core/output-contracts.md`
10. `core/templates/*` e `core/skills/*` aplicáveis à demanda
11. Demais documentos auxiliares em `_docs/`

## 3) Prioridades técnicas específicas

- O agente **MUST** seguir a prioridade operacional do produto: segurança > deduplicação > relevância de nicho > formato de entrega.
- O agente **MUST** preservar o paradigma IA-FIRST (orquestrador + SKILLs + especialistas) em mudanças arquiteturais.
- O agente **MUST** evitar envio de briefing vazio; na ausência de itens novos, deve produzir status sem repetição de conteúdo.
- O agente **MUST** preservar persistência pré-envio de artefatos (`briefing.md`/`briefing.txt` e `briefing.mp3`) antes do dispatch no Telegram.
- O agente **MUST** evitar mudanças em variáveis de ambiente públicas sem justificativa explícita em documentação.
- O agente **SHOULD** manter SKILLs isoladas e reusáveis, com baixo acoplamento entre integrações e lógica de orquestração.
