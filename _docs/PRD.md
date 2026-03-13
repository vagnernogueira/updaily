# PRD - UpDaily: Agente de Curadoria Multimodal (IA + Markdown)

O **UpDaily** é uma plataforma de curadoria de notícias **IA-FIRST**, *stateless* e *developer-centric*, que transforma uma lista de fontes em Markdown em um briefing matinal (texto + áudio) via Telegram. O projeto foca em alta personalização por IA, utilizando a própria chave de API do usuário para garantir privacidade e controle de custos.

---

## 1. Visão Geral

* **Nome do Produto:** UpDaily
* **Status:** Especificação (MVP)
* **Objetivo:** Filtrar o excesso de informação (ruído) e entregar apenas o "Alpha" (sinal) em nichos específicos.
* **Canais de Entrega:** Telegram (mensagem formatada e áudio de até 3 min).
* **Paradigma de Execução:** Agente Orquestrador + SKILLs + Agentes Especialistas por Nicho.

---

## 2. Requisitos Funcionais

### 2.1 Interface baseada em Markdown

O controle da aplicação é feito exclusivamente por meio de um arquivo `.md` (hospedado em Gist ou URL raw).

* O sistema deve realizar o parsing de links (RSS ou URLs diretas).
* O sistema deve interpretar anotações/descrições abaixo de cada link para usá-las como "diretrizes de curadoria" para a IA.
* O sistema deve mapear cada seção de nicho do Markdown para um contexto de execução de agente especialista.

### 2.2 Modelo IA-FIRST com Agentes e SKILLs

* O fluxo principal deve ser conduzido por um **Agente Orquestrador** acionado por prompt de execução diária.
* O orquestrador deve decidir quando invocar **SKILLs** (ferramentas) e quando delegar para agentes especialistas.
* Cada **SKILL** deve encapsular uma capacidade operacional específica (ingestão, fetch, deduplicação, síntese, persistência, dispatch).
* O runtime deve impor limites operacionais configuráveis (ex.: máximo de passos, timeout e orçamento de tokens).
* O agente deve operar com regras explícitas de segurança e escopo (policy/ruleset) antes de executar chamadas externas.

### 2.3 Curadoria e Sumarização via IA

* **Multi-IA:** Suporte a múltiplos provedores (OpenAI, Gemini, Anthropic, Ollama) via biblioteca unificada.
* **Agentes Especialistas por Nicho:** A IA deve permitir agentes especializados (ex.: Cripto, IA, Macro) para filtrar com maior precisão conforme diretrizes do Markdown.
* **Consolidação Orquestrada:** O Agente Orquestrador deve unificar as saídas dos especialistas em um resumo final consistente e sem duplicidade.
* **Personalização de Voz:** Geração de um roteiro de áudio dinâmico de no máximo 180 segundos.

### 2.4 Persistência Local e Histórico

* O sistema não utiliza banco de dados relacional externo.
* **Deduplicação:** Uso de um banco SQLite local (`/app/data/updaily.db`) para armazenar hashes/IDs das notícias já enviadas, evitando repetições em disparos subsequentes.
* **Estado de Execução:** O SQLite deve armazenar metadados mínimos de execução (timestamp, status e quantidade de itens processados/enviados).
* **Rastreabilidade do Agente:** O SQLite deve armazenar trilha resumida da execução do agente (skills acionadas, tempo total e resultado final).

### 2.5 Entrega Multimodal

* **Persistência Pré-Envio:** Antes do envio ao Telegram, o sistema deve salvar no volume persistente:
  * Briefing em texto (`.md` ou `.txt`).
  * Arquivo de áudio (`.mp3`) gerado via TTS.
* **Telegram Bot:** Envio do relatório com: título, resumo e link original.
* **Voice Briefing:** Envio de um arquivo `.mp3` gerado via TTS (Text-to-Speech).

### 2.6 Regras de Execução do Agente

* O agente deve obedecer ordem de prioridade: segurança > deduplicação > relevância de nicho > formato de entrega.
* O agente não deve enviar briefing vazio; em ausência de itens novos, deve enviar resumo de status sem conteúdo repetido.
* O agente deve preferir fontes com diretrizes explícitas e sinalizar conflitos de instrução entre nichos.
* O agente deve registrar o motivo de descarte de itens não selecionados em trilha de execução resumida.

---

## 3. Arquitetura Técnica

### 3.1 Stack Tecnológica

| Componente | Tecnologia |
| --- | --- |
| **Linguagem** | Python 3.11+ |
| **Runtime de Agentes** | Python + LiteLLM (orquestrador e especialistas) |
| **TTS (Voz)** | OpenAI TTS ou ElevenLabs API |
| **Parsing** | BeautifulSoup4 / Feedparser / PyMarkdown |
| **Integração Bot** | python-telegram-bot |
| **Persistência Local** | SQLite (`sqlite3`) + volume `/app/data` |
| **Runtime** | Docker / Podman |

### 3.2 Fluxo de Dados

1. **Trigger:** Cron (externo) inicia o container.
2. **Prompt Bootstrap:** O runtime monta prompt de execução e carrega ruleset/políticas do agente.
3. **Context Load:** O Agente Orquestrador baixa `sources.md` e abre SQLite (`/app/data/updaily.db`).
4. **Plan/Act Loop:** O orquestrador chama SKILLs de ingestão e extração e decide delegação para especialistas por nicho.
5. **Specialist Curation:** Agentes especialistas filtram e resumem itens por nicho com base nas diretrizes do Markdown.
6. **Merge & Dedup:** O orquestrador consolida saídas, remove redundâncias e valida consistência final.
7. **Synthesis:** Gera briefing textual e roteiro de áudio; converte para `.mp3`.
8. **Persist:** Salva briefing textual, áudio e trilha de execução no volume persistente.
9. **Dispatch:** Envia ao Telegram e atualiza SQLite com IDs, métricas e status da execução.

---

## 4. Especificação da Interface (Markdown)

O arquivo `sources.md` deve seguir o padrão:

```markdown
# Configuração UpDaily

## [Nicho: Cripto & DeFi]
- https://exemplo.com/rss
  > Focar apenas em atualizações de rede e governança.
- https://outro-site.com/noticias
  > Ignorar notícias de preço; focar em tecnologia.

## [Nicho: Inteligência Artificial]
- https://feed.ai.com
  > Resumir novos modelos open-source lançados no dia.
  
## [Mercados e Finanças]
- https://br.investing.com/rss/news.rss 
  > Foque em indicadores macroeconômicos e taxa Selic.
- https://www.infomoney.com.br/feed/
  > Apenas notícias que afetem o setor imobiliário.

## [Bitcoin e Cripto]
- https://cointelegraph.com.br/rss
  > Priorize notícias sobre Ethereum e DeFi. Ignorar NFTs.

```

---

## 5. Deployment e Containerização

O projeto será distribuído como uma imagem única, configurada por variáveis de ambiente (`.env`):

* `TELEGRAM_TOKEN`: Token do bot do Telegram.
* `USER_CHAT_ID`: ID do usuário que receberá as notícias.
* `MARKDOWN_URL`: Link para o arquivo de fontes.
* `IA_PROVIDER`: Ex: `openai`, `gemini`, `anthropic`.
* `IA_API_KEY`: Chave da API do provedor escolhido.
* `TTS_PROVIDER`: Provedor de voz.
* `SQLITE_PATH`: Caminho do banco SQLite (default: `/app/data/updaily.db`).
* `OUTPUT_DIR`: Diretório para armazenar saídas geradas (default: `/app/data/outputs`).
* `ORCHESTRATOR_MODEL`: Modelo usado pelo Agente Orquestrador.
* `SPECIALIST_MODEL`: Modelo padrão para agentes especialistas por nicho.
* `AGENT_MAX_STEPS`: Máximo de passos por execução.
* `AGENT_TIMEOUT_SECONDS`: Tempo máximo da execução do agente.
* `AGENT_RULESET_PATH`: Caminho do arquivo de regras/políticas do agente.

### 5.1 Estrutura do Volume Persistente

```text
/app/data/
  updaily.db
  outputs/
    2026-03-11/
      briefing.md
      briefing.mp3
```

**Exemplo de execução:**

```bash
podman run --env-file .env -v ./data:/app/data updaily-app

```

---
