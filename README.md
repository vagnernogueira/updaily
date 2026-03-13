# UpDaily

> Plataforma IA-FIRST de curadoria multimodal (texto + áudio) para briefing diário via Telegram, orientada por fontes em Markdown e executada por agentes + skills.

## Visão Geral

O UpDaily processa uma lista de fontes definida em um arquivo Markdown remoto, aplica diretrizes de curadoria por nicho e gera um briefing diário com resumo textual e áudio. O foco do MVP é reduzir ruído informacional com execução simples em container, persistência local em volume e integração com provedores de IA e TTS.

No direcionamento atual, o projeto deixa de ser um pipeline rigidamente programático e passa a operar com um **Agente Orquestrador** que recebe um prompt de execução (disparado por cron) e utiliza **SKILLs** para completar o fluxo ponta a ponta. O orquestrador pode delegar curadoria para **agentes especialistas por nicho** (ex.: Cripto, IA, Macro), buscando melhor precisão no filtro de sinal.

## Stack de Tecnologias

- **Linguagem:** Python 3.11+
- **Framework principal:** Runtime de agentes em Python (sem framework web no MVP)
- **Bibliotecas principais:** LiteLLM, BeautifulSoup4, Feedparser, python-telegram-bot
- **Banco de dados:** SQLite (`sqlite3`)
- **Infraestrutura:** Docker/Podman + cron externo

## Principais Funcionalidades

- Execução IA-FIRST em modo bootstrap com **Agente Orquestrador** inicial.
- **Arquitetura de SKILLs** versionada (`ingest_sources`, `merge_briefing`, `persist_outputs`, `dispatch_telegram`).
- **Agentes especialistas por nicho** registrados em modo stub para preparar a expansão do MVP.
- Inicialização automática de SQLite local para trilha de execução e base de deduplicação.
- Persistência do briefing textual e da trilha de execução em volume local.
- Empacotamento e execução padronizados com `Containerfile`, `compose.yaml` e `Makefile`.

## Guia de Onboarding

### Pré-requisitos

- Python >= 3.11
- Podman ou Docker >= 24.x
- Acesso a token de bot do Telegram
- Chave de API de um provedor de IA compatível
- (Opcional) Chave de API do provedor de TTS

### Instalação e Configuração

```bash
# 1. Clone o repositório
git clone https://github.com/org/updaily.git
cd updaily

# 2. Crie e configure as variáveis de ambiente
cp .env.example .env

# 3. Edite o .env com seus tokens/chaves
```

Dependências locais para execução sem container:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Variáveis mínimas esperadas no `.env`:

- `TELEGRAM_TOKEN`
- `USER_CHAT_ID`
- `MARKDOWN_URL`
- `IA_PROVIDER`
- `IA_API_KEY`
- `TTS_PROVIDER`
- `SQLITE_PATH` (default: `/app/data/updaily.db`)
- `OUTPUT_DIR` (default: `/app/data/outputs`)
- `ORCHESTRATOR_MODEL` (modelo do agente orquestrador)
- `SPECIALIST_MODEL` (modelo padrão dos agentes especialistas)
- `AGENT_MAX_STEPS` (limite de passos por execução para controle de custo)
- `AGENT_TIMEOUT_SECONDS` (tempo máximo previsto para a execução)
- `AGENT_RULESET_PATH` (arquivo de regras/políticas do agente)
- `LOG_LEVEL` (default: `INFO`)

### Como Compilar

```bash
podman build -f Containerfile -t updaily-app .
```

### Como Executar

```bash
# Execução padronizada via compose
cp .env.example .env
make build
make up
```

Execução direta sem compose:

```bash
podman run --rm --env-file .env -v ./data:/app/data updaily-app
```

Execução local sem container:

```bash
make run-local
```

### Fluxo de Execução (IA-FIRST)

1. O cron dispara o container.
2. O runtime carrega o `.env`, inicializa o SQLite e monta o contexto do Agente Orquestrador.
3. O orquestrador executa as SKILLs de bootstrap e registra o plano de especialistas por nicho.
4. O sistema persiste `briefing.md` e `execution-trace.json` em `data/outputs/YYYY-MM-DD/`.
5. O dispatch para Telegram permanece desacoplado em modo stub até a próxima fatia do MVP.

### Comandos Operacionais

```bash
make build   # build da imagem via compose
make up      # sobe a execução padronizada
make down    # derruba a stack
make logs    # acompanha logs do serviço
```

Se estiver usando Podman, sobrescreva as variáveis do `Makefile` no comando:

```bash
make build CONTAINER_RUNTIME=podman COMPOSE_CMD="podman compose"
```

### Artefatos Gerados

- `data/updaily.db`: banco SQLite com tabela de execuções e base inicial de deduplicação.
- `data/outputs/YYYY-MM-DD/briefing.md`: briefing textual do bootstrap.
- `data/outputs/YYYY-MM-DD/execution-trace.json`: trilha resumida da execução.

### Status do Baseline

- O repositório já possui baseline executável em Python 3.11+.
- A execução atual é segura para bootstrap local e não depende de integrações externas para iniciar.
- Curadoria via IA, TTS real e envio efetivo ao Telegram permanecem como próximas entregas do MVP.

### Como Executar os Testes

```bash
# Placeholder para suíte de testes do projeto
pytest
```

## Ondas de Desenvolvimento

Histórico de ondas de entrega do projeto:

| Onda | Nome | Status | Período | Pasta |
| ---- | ---- | ------ | ------- | ----- |
| 1 | MVP | Em andamento | 2026-03 / - | [_docs/1-mvp/](./_docs/1-mvp/) |

## Documentação Adicional

Para aprofundamento técnico, consulte os seguintes documentos:

- [Arquitetura do Sistema](./_docs/ARCHITECTURE.md) — Detalhes de arquitetura, stack e padrões de implementação.
- [PRD do Projeto](./_docs/PRD.md) — Escopo funcional e requisitos de produto do MVP.
- [Documentação do Projeto](./_docs/) — Repositório centralizado de documentação técnica por ondas.
