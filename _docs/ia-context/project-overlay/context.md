# UpDaily — Contexto do Projeto

## Escopo do projeto (baseline MVP)

- Produto: plataforma IA-FIRST de curadoria multimodal (texto + áudio) com entrega diária via Telegram.
- Paradigma: execução por Agente Orquestrador com SKILLs e delegação para agentes especialistas por nicho.
- Núcleo funcional: ingestão de fontes em Markdown, curadoria com IA, deduplicação, síntese, persistência e dispatch.

## Baseline factual ancorado no estado atual

### Stack principal

- Runtime: Python 3.11+.
- IA: LiteLLM com suporte multi-provider (OpenAI, Gemini, Anthropic, Ollama).
- Parsing: BeautifulSoup4, Feedparser, PyMarkdown.
- Mensageria: `python-telegram-bot`.
- TTS: OpenAI TTS ou ElevenLabs.
- Persistência: SQLite (`sqlite3`) em volume local.
- Infra: Docker/Podman com acionamento por cron externo.

### Persistência e trilha operacional

- Banco local em `SQLITE_PATH` (default: `/app/data/updaily.db`).
- Artefatos em `OUTPUT_DIR` (default: `/app/data/outputs`).
- Persistência pré-envio obrigatória de briefing textual e áudio `.mp3`.
- Registro mínimo de execução: timestamp, status, contagens e trilha resumida do agente.

### Entradas, saídas e configuração

- Entrada principal: arquivo Markdown remoto (`MARKDOWN_URL`) com fontes e diretrizes por nicho.
- Saída principal: briefing diário textual + áudio no Telegram.
- Variáveis críticas: `TELEGRAM_TOKEN`, `USER_CHAT_ID`, `MARKDOWN_URL`, `IA_PROVIDER`, `IA_API_KEY`, `TTS_PROVIDER`, `ORCHESTRATOR_MODEL`, `SPECIALIST_MODEL`, `AGENT_MAX_STEPS`, `AGENT_TIMEOUT_SECONDS`, `AGENT_RULESET_PATH`.

### Fluxo operacional (alto nível)

1. Cron dispara o container.
2. Runtime monta prompt bootstrap e carrega ruleset/políticas.
3. Orquestrador executa loop plan-act-observe com SKILLs.
4. Especialistas por nicho curam conteúdo quando delegados.
5. Orquestrador consolida, deduplica, gera briefing texto/áudio, persiste e envia.
