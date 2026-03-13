# UpDaily — Workflow Overrides

Estas regras complementam o `core/workflow.md` apenas para este projeto.

- O agente **SHOULD** trabalhar em etapas quando a demanda for multi-fase.
- O agente **MUST** priorizar validação estática/lint ao final da implementação, corrigindo apenas problemas dentro do escopo da demanda.
- O agente **MUST NOT** executar build de imagem/container e execução end-to-end com serviços externos, salvo solicitação explícita.
- O agente **MUST** validar coerência com variáveis de ambiente e contratos documentados no MVP quando a mudança tocar execução do agente.
- Ao finalizar, o agente **MUST** entregar resumo objetivo, arquivos alterados, impactos e validações recomendadas.
