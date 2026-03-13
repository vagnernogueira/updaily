# Arquitetura do UpDaily

> **Localização obrigatória deste documento:** `_docs/ARCHITECTURE.md`

## 1. Visão Arquitetural

O UpDaily adota uma arquitetura de **runtime IA-FIRST orientado a agentes**. A execução é acionada por cron externo, que dispara um prompt de bootstrap para o **Agente Orquestrador**. Esse agente coordena a execução por meio de **SKILLs** e pode delegar curadoria para **agentes especialistas por nicho** antes de consolidar e despachar o briefing diário.

Justificativa da escolha:

- Alinhamento ao objetivo de tornar o produto efetivamente IA-FIRST, com decisão dinâmica de execução.
- Maior flexibilidade para evolução de capacidades sem acoplamento rígido em pipeline fixo.
- Reuso de capacidades por meio de SKILLs independentes e testáveis.
- Modelo adequado ao requisito de execução stateless com estado mínimo persistido em volume (`SQLite` + artefatos).

## 2. Stack de Tecnologias Detalhado

| Camada | Tecnologia | Versão | Justificativa |
| ------ | ---------- | ------ | ------------- |
| Runtime | Python | 3.11+ | Runtime das SKILLs e dos adaptadores de ferramentas. |
| Orquestração de IA | LiteLLM | atual estável | Base de inferência para agente orquestrador e especialistas multi-provider. |
| Parsing/Extração | BeautifulSoup4, Feedparser, PyMarkdown | atuais estáveis | Cobertura para RSS, HTML e parsing de instruções em Markdown. |
| TTS | OpenAI TTS ou ElevenLabs | atual estável | Geração de áudio do briefing diário com flexibilidade de provedor. |
| Mensageria | python-telegram-bot | atual estável | Envio de briefing textual e áudio para canal de entrega. |
| Persistência local | SQLite (`sqlite3`) | 3.x | Deduplicação, histórico e metadados de execução em arquivo único. |
| Infraestrutura | Docker/Podman + cron externo | 24.x+ | Portabilidade e agendamento desacoplado da aplicação. |

## 3. Diagrama de Arquitetura (ASCII ou Mermaid)

```ascii
Cron externo
    |
    v
Container UpDaily (Agent Runtime)
    |
    +--> [Prompt Bootstrap + Ruleset]
    +--> [Agente Orquestrador]
            |
            +--> [Skill Registry]
                    |
                    +--> ingest_sources
                    +--> fetch_content
                    +--> dedup_check
                    +--> specialist_curate
                    +--> merge_briefing
                    +--> generate_tts
                    +--> persist_outputs
                    +--> dispatch_telegram
            |
            +--> [Agentes Especialistas por Nicho]
                    +--> crypto_specialist
                    +--> ai_specialist
                    +--> macro_specialist
            |
            +--> [Execution Trace + SQLite]

Volume persistente (/app/data)
    |- updaily.db
    '- outputs/YYYY-MM-DD/
         |- briefing.md
         '- execution-trace.json
```

## 4. Estrutura de Pastas

Estrutura alvo inicial para implementação:

```filesystem
.
├── .env.example
├── Containerfile
├── Makefile
├── README.md
├── compose.yaml
├── requirements.txt
├── _docs/
│   ├── PRD.md
│   ├── ARCHITECTURE.md
│   └── 1-mvp/
├── data/
│   └── outputs/
├── src/
│   ├── agent_runtime/     # Loop plan-act-observe, limites e políticas
│   ├── orchestrator/      # Prompt principal e decisão de invocação de skills
│   ├── specialists/       # Agentes por nicho (cripto, IA, macro...)
│   ├── skills/            # Skills com scripts e tool adapters isolados
│   ├── integrations/      # LiteLLM, Telegram, TTS, RSS/Web
│   ├── storage/           # SQLite, deduplicação e trilha de execução
│   └── app.py             # Entry-point que dispara o agente orquestrador
└── agent-workspace/
```

## 5. Componentes e Módulos

### 5.1 Agent Runtime (`agent_runtime`)

- **Responsabilidade:** Executar o ciclo plan-act-observe, impor limites (passos, timeout, orçamento) e aplicar ruleset.
- **Localização:** `src/agent_runtime/`
- **Dependências:** LiteLLM, políticas locais e registry de SKILLs.
- **Destaque:** Núcleo do paradigma IA-FIRST.

### 5.2 Agente Orquestrador (`orchestrator`)

- **Responsabilidade:** Interpretar objetivo diário, decidir uso de SKILLs e delegar para especialistas quando necessário.
- **Localização:** `src/orchestrator/`
- **Dependências:** `agent_runtime`, `skills`, `specialists`.
- **Destaque:** No baseline atual, coordena o fluxo de bootstrap, persistência e dispatch stub.

### 5.3 Agentes Especialistas (`specialists`)

- **Responsabilidade:** Curadoria por nicho com instruções contextualizadas do Markdown.
- **Localização:** `src/specialists/`
- **Dependências:** LiteLLM + políticas de nicho.
- **Destaque:** O baseline registra plano de especialistas em modo stub para manter o desenho IA-FIRST sem acoplar integrações finais.

### 5.4 SKILLs (`skills`)

- **Responsabilidade:** Encapsular capacidades operacionais em módulos reusáveis (ingestão, dedup, síntese, persistência, dispatch).
- **Localização:** `src/skills/`
- **Dependências:** adaptadores em `integrations` e contratos do runtime.
- **Destaque:** O baseline implementa `ingest_sources`, `merge_briefing`, `persist_outputs` e `dispatch_telegram`.

### 5.5 Integrações (`integrations`)

- **Responsabilidade:** Adaptar APIs externas (LiteLLM, Telegram, TTS, RSS/Web) para uso pelas SKILLs.
- **Localização:** `src/integrations/`
- **Dependências:** bibliotecas de integração já definidas na stack.
- **Destaque:** O baseline implementa fetch de Markdown remoto e um cliente de Telegram em modo seguro/stub.

### 5.6 Persistência (`storage`)

- **Responsabilidade:** Gerenciar deduplicação, histórico, metadados e trilha resumida de execução do agente no SQLite.
- **Localização:** `src/storage/`
- **Dependências:** `sqlite3` (stdlib).
- **Destaque:** Base de rastreabilidade e controle de repetição do briefing.

### 5.7 Entrega (SKILL de dispatch)

- **Responsabilidade:** Persistir artefatos de saída e enviar mensagem/áudio ao Telegram.
- **Localização:** `src/skills/dispatch_telegram.py`
- **Dependências:** `python-telegram-bot`.
- **Destaque:** No baseline, a persistência do briefing ocorre antes do dispatch e o envio fica stubado quando não houver integração ativa.

## 6. Padrões Adotados

- **Padrão de nomenclatura:** `snake_case` para módulos/funções e `PascalCase` para classes.
- **Padrão de commit:** Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`).
- **Gerenciamento de estado:** Estado efêmero por execução do agente + persistência local em SQLite/arquivos.
- **Tratamento de erros:** Falha isolada por SKILL, observabilidade por trilha de execução e códigos de saída não-zero em erro fatal.
- **Guardrails do agente:** Ordem de prioridade operacional (segurança > deduplicação > relevância > formato de entrega).

## 7. Arquivos Importantes

| Arquivo | Descrição |
| ------- | --------- |
| `README.md` | Visão geral, onboarding e comandos operacionais básicos. |
| `_docs/PRD.md` | Requisitos funcionais e não funcionais do MVP. |
| `_docs/ARCHITECTURE.md` | Referência arquitetural e padrões técnicos. |
| `Containerfile` | Empacotamento do runtime e dependências da aplicação. |
| `compose.yaml` | Execução padronizada com volume persistente e `env-file`. |
| `Makefile` | Atalhos operacionais para build, up, down e logs. |
| `.env.example` | Contrato de configuração via variáveis de ambiente. |
| `src/skills/` | Catálogo de SKILLs operacionais e seus adaptadores de ferramenta. |

## 8. Guia de Implementação

Exemplo simplificado de contrato de SKILL e registro de execução:

```python
# src/skills/base.py
from dataclasses import dataclass
from typing import Protocol, Any


@dataclass
class SkillContext:
    run_id: str
    objective: str
    budget_tokens: int


class Skill(Protocol):
    name: str

    def execute(self, context: SkillContext, payload: dict[str, Any]) -> dict[str, Any]:
        ...
```

## 9. Dependências Externas e Integrações

| Dependência | Tipo | Contato/Link | Criticidade | Introduzida na Onda |
| ----------- | ---- | ------------ | ----------- | ------------------- |
| Telegram Bot API | Serviço externo | [core.telegram.org/bots/api](https://core.telegram.org/bots/api) | Alta | Onda 1 |
| OpenAI / Gemini / Anthropic / Ollama | Serviço externo / modelo | Provedor selecionado via `IA_PROVIDER` | Alta | Onda 1 |
| OpenAI TTS ou ElevenLabs | Serviço externo | Configurado via `TTS_PROVIDER` | Média | Onda 1 |
| Fontes RSS/URLs do usuário | Fonte externa | Definidas em `sources.md` | Alta | Onda 1 |

## 10. Histórico de Ondas

### Onda 1 — MVP

- **Principais Alterações Arquiteturais:** Runtime IA-FIRST com agente orquestrador, especialistas por nicho, SKILLs operacionais e trilha de execução em SQLite.
- **ADRs Relacionados:** A definir durante a implementação da onda.

## 11. Diretriz de Diagramas

- Prefira **ASCII** quando o objetivo for velocidade de edição e diffs simples em Git.
- Use **Mermaid** para fluxos mais densos, diagramas de sequência e evolução de arquitetura.
