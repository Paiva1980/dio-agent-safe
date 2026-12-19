# DIO Agent — Especialização em Cibersegurança (`vulnerability-analysis`)

Evolução do repositório base [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para atuar como mentor defensivo de Segurança da Informação (AppSec e infraestrutura), utilizando apenas arquivos de instrução, persona e conhecimento — sem treinamento de novos modelos.

## Especialização criada e motivo

Foi adicionada a skill **`vulnerability-analysis`**, que orienta o agente a **perguntar o contexto antes de sugerir comandos**, explicar o conceito técnico da falha, avaliar riscos de forma estruturada e recomendar boas práticas defensivas. O objetivo é transformar o agente em um mentor que ensina o estudante a pensar como um analista de segurança.

## Arquivos criados e alterados

- **`AGENTS.md`** *(alterado)*: inclusão de `agent/knowledge/security-basics.md` na base de conhecimento, adição da skill na tabela `## Skills` e reforço da seção `## Security Skills`.
- **`agent/persona.md`** *(alterado)*: definição da postura de mentor em segurança da informação (pedir contexto antes de agir e avaliar impacto, probabilidade e severidade).
- **`agent/knowledge/security-basics.md`** *(criado)*: base conceitual cobrindo vulnerabilidade, ameaça, risco, tríade CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas.
- **`skills/vulnerability-analysis/SKILL.md`** *(criado)*: roteiro passo a passo (`name` e `description` em YAML) com regras defensivas e formato padronizado de análise.
- **`skills/vulnerability-analysis/README.md`** *(criado)*: documentação resumida do objetivo e fluxo da skill para leitura humana.
- **`labs/app_lab.py`** *(criado)*: código de laboratório em SQLite usado para validar a análise de SQL Injection (concatenação direta vs. consulta parametrizada).

## Como rodar no Hermes

Abra o terminal **dentro da pasta do projeto** (essencial para que o harness encontre os arquivos locais) e execute:

```bash
hermes
```

## Melhoria escolhida

- Formato padronizado de análise: todas as respostas seguem uma estrutura consistente destacando Resumo, Conceito, Impacto, Probabilidade e Severidade (Baixa, Média, Alta ou Crítica, com referência ao MITRE ATT&CK / CWE quando aplicável), Investigação, Correção e Aprendizado.

- Validação em infraestrutura e AppSec: testes práticos simulando um servidor Ubuntu de laboratório exposto na internet e um código de login vulnerável a SQL Injection (labs/app_lab.py), comprovando que o agente lê os arquivos locais, solicita contexto antes de sugerir comandos, classifica a falha (CWE-89 / T1190) e conduz a correção até a validação final.

## Evidência de execução

### 1. Infraestrutura — servidor Ubuntu exposto
Leitura automática de `persona.md`, `security-basics.md` e `SKILL.md`, recusa em assumir severidade sem contexto e pergunta final sobre portas e serviços expostos:

![Execução do Hermes analisando servidor Ubuntu exposto](docs/evidencia-hermes-ubuntu.png)

### 2. AppSec — análise inicial de SQL Injection (`labs/app_lab.py`)
Inspeção do arquivo de laboratório vulnerável e prompt utilizado no Hermes:

![Análise inicial de SQL Injection em app_lab.py](docs/evidencia-hermes-appsec-analise.png)

### 3. AppSec — diagnóstico e correção (CWE-89 / MITRE ATT&CK T1190)
Identificação da falha por interpolação direta, avaliação de risco, reescrita com consulta parametrizada (`?`) e pergunta de verificação:

![Correção e classificação CWE-89 / T1190 no Hermes](docs/evidencia-hermes-appsec-correcao.png)

### 4. AppSec — revisão estática e pontos de atenção
Revisão estática apontando uma versão anterior em leitura e recomendando hash de senha, fechamento de conexão e persistência adequada para produção:

![Revisão estática e pontos de atenção no Hermes](docs/evidencia-hermes-appsec-revisao-estatica.png)

### 5. AppSec — confirmação final da consulta parametrizada
Validação final de que `labs/app_lab.py` usa dois placeholders (`?`) com a tupla `(usuario, senha)` e registro da divergência de leitura anterior:

![Confirmação da consulta parametrizada em app_lab.py](docs/evidencia-hermes-appsec-confirmacao.png)

---

# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | [https://antigravity.google/docs](https://antigravity.google/docs) |
| Claude Code | [https://code.claude.com/docs](https://code.claude.com/docs) |
| Codex | [https://developers.openai.com/codex](https://developers.openai.com/codex) |
| OpenCode | [https://opencode.ai/docs](https://opencode.ai/docs) |
| Hermes | [https://hermes-agent.nousresearch.com/docs](https://hermes-agent.nousresearch.com/docs) |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone [https://github.com/digitalinnovationone/dio-agent.git](https://github.com/digitalinnovationone/dio-agent.git)`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Avalia contexto, impacto, probabilidade, severidade e mitigação de falhas de segurança | "Tenho um servidor Ubuntu exposto, o que devo avaliar?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```text
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```text
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```text
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```text
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-safe/
├── README.md                                      Este guia
├── AGENTS.md                                      Definição do agente (lida pelo harness)
├── CLAUDE.md                                      Atalho para o Claude Code
├── agent/
│   ├── persona.md                                 A personalidade e o tom do agente
│   └── knowledge/                                 O que o agente sabe sobre a DIO e segurança
│       └── security-basics.md                     Fundamentos de segurança da informação
├── labs/
│   └── app_lab.py                                 Código de laboratório (login com SQLite)
├── skills/                                        Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
└── docs/
    ├── evidencia-hermes-ubuntu.png                Print: cenário de infraestrutura (Ubuntu exposto)
    ├── evidencia-hermes-appsec-analise.png        Print: análise inicial de app_lab.py
    ├── evidencia-hermes-appsec-correcao.png       Print: diagnóstico CWE-89/T1190 e correção
    ├── evidencia-hermes-appsec-revisao-estatica.png Print: revisão estática e pontos de atenção
    ├── evidencia-hermes-appsec-confirmacao.png    Print: confirmação da consulta parametrizada
    ├── glossary.md                                Glossário de termos
    └── youcom-mcp.md                              Como conectar a busca do You.com

```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
