# TODO

- Definir contrato do Agent Runtime (prompt bootstrap, limites de execução, ruleset e formato de trilha).
- Estruturar catálogo de SKILLs (ingestão, fetch, dedup, curadoria especialista, síntese, persistência, dispatch).
- Implementar Agente Orquestrador com decisão dinâmica de SKILLs e delegação para especialistas por nicho.
- Implementar agentes especialistas por nicho (ex.: Cripto, IA, Macro) com prompts e critérios de curadoria.
- Integrar persistência de trilha do agente no SQLite (skills acionadas, duração, resultado e descartes).
- Criar Dockerfile e ambiente de execução com variáveis de runtime de agentes.
- Executar dry-run ponta a ponta do fluxo IA-FIRST e iterar guardrails/custos.