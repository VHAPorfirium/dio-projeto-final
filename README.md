# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ GuardAI: a especialização em cibersegurança

Este repositório é o **projeto final do bootcamp DIO + Santander "Fundamentos de Cibersegurança"** (desafio GuardAI) e parte do DIO Agent original, do repositório [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), usado como ponto de partida.

A especialização transforma o agente em um **mentor de segurança (AppSec)**: em vez de responder direto, ele entende o contexto, avalia impacto, probabilidade e severidade e orienta a correção — do jeito que um profissional de segurança faria. Nenhum modelo é treinado: o agente aprende pelo que está escrito nos arquivos.

### Por que especializar

Um agente genérico responde perguntas. Um mentor de segurança precisa fazer as perguntas certas **antes** de agir: a mesma falha muda de gravidade conforme o sistema, os dados e a exposição. Sem contexto, até uma sugestão bem-intencionada pode ser errada — ou perigosa. A especialização ensina o agente a pensar como um profissional: contexto primeiro, análise depois, correção conduzida e validação no final.

### Arquivos criados ou alterados

| Arquivo | O que foi feito |
|---------|-----------------|
| `skills/vulnerability-analysis/SKILL.md` | **Criado.** A skill nova: roteiro de análise de vulnerabilidades (perguntar o contexto, identificar a falha, avaliar o risco no formato padrão, explicar a exploração, citar o MITRE ATT&CK, orientar a correção e validar com nova varredura). |
| `skills/vulnerability-analysis/README.md` | **Criado.** Explica a skill para pessoas: o que faz, quando usar e exemplo de uso. |
| `agent/knowledge/security-basics.md` | **Criado.** Fundamentos de segurança: vulnerabilidade, ameaça e risco, a tríade confidencialidade, integridade e disponibilidade (CIA) e boas práticas de defesa. |
| `agent/persona.md` | **Alterado.** Trecho GuardAI: o agente também atua como mentor especialista em AppSec. |
| `AGENTS.md` | **Alterado.** Skill nova na tabela de skills e conhecimento novo na base de conhecimento. |
| `README.md` | **Alterado.** Esta seção, a skill nova na tabela e a estrutura atualizada. |
| `examples/app-vulneravel.py` | **Criado.** Login em Python + sqlite3 com SQL Injection (laboratório). |
| `examples/app-corrigido.py` | **Criado.** O mesmo login, com consulta parametrizada. |
| `examples/README.md` | **Criado.** Explica os dois exemplos e como rodar. |
| `docs/exemplo-analise-app-py.md` | **Criado.** Evidência da análise no formato estruturado da skill. |
| `docs/exemplo-perguntas-contexto.md` | **Criado.** Exemplo de conversa em que o agente pergunta o contexto antes de agir. |
| `docs/testes.md` | **Criado.** Comandos e saídas reais dos testes dos exemplos. |
| `.gitignore` | **Alterado.** Bancos de teste gerados (`examples/*.db`) não são versionados. |

### A melhoria escolhida

Das ideias para evoluir, a escolhida foi: **a análise sai sempre no mesmo formato estruturado — Impacto, Probabilidade e Severidade — para comparar casos**, com validação por nova varredura após a correção.

Na prática, isso significa que toda avaliação de risco do agente apresenta os três campos, sempre nessa ordem, cada um com uma frase de justificativa — seja um SQL Injection no login ou uma configuração insegura num servidor. Como o formato não muda, o estudante compara casos e aprende a priorizar: uma falha de impacto alto e probabilidade alta é crítica e vem primeiro; uma de impacto baixo e probabilidade baixa pode esperar. E a análise só termina depois da nova varredura confirmar que a correção mitigou a falha.

### Como rodar o agente no Hermes

O Hermes é o harness usado nas aulas. Para rodar este projeto nele:

1. Instale o Hermes seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs
2. Baixe este repositório (veja o passo 2 de [Comece em 3 passos](#-comece-em-3-passos), trocando a URL pelo endereço deste repositório).
3. **Abra o terminal na pasta do projeto** — o Hermes precisa rodar com o terminal aberto na pasta que tem o `AGENTS.md`, senão ele não encontra os arquivos do agente.
4. Inicie o Hermes nesse terminal e converse com o agente.

> ⚠️ **Cuidado que pega muita gente:** rode o Hermes num terminal aberto na pasta do projeto. Aberto em outro lugar, ele não encontra os seus arquivos.

Também funciona nos outros harnesses da lista (Antigravity, Claude Code, Codex, OpenCode) — o agente é o mesmo, só muda a sala.

### Testando a skill

O exemplo completo está em [`examples/`](examples/) e a evidência em [`docs/`](docs/):

```bash
cd examples

# A falha: a injeção burla o login sem a senha
python app-vulneravel.py --usuario "' OR '1'='1' --" --senha qualquer

# A correção: a mesma injeção é bloqueada
python app-corrigido.py --usuario "' OR '1'='1' --" --senha qualquer
```

A análise estruturada (SQL Injection, CWE-89, MITRE ATT&CK T1190) está em [`docs/exemplo-analise-app-py.md`](docs/exemplo-analise-app-py.md), e os comandos e saídas reais dos testes, em [`docs/testes.md`](docs/testes.md). Tudo em laboratório local, com banco sqlite3 e dados fictícios.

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
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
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
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa uma possível vulnerabilidade como um profissional de AppSec: pergunta o contexto, avalia impacto, probabilidade e severidade e conduz a correção | "Acho que meu login tem SQL Injection, me ajuda a confirmar?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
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
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente (inclui o trecho GuardAI)
│   └── knowledge/           O que o agente sabe sobre a DIO e sobre segurança
│       └── security-basics.md   Fundamentos de segurança (GuardAI)
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
│   └── vulnerability-analysis/  Skill nova: análise de vulnerabilidades
├── examples/                Login vulnerável e corrigido (laboratório)
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    ├── exemplo-analise-app-py.md      Evidência da análise estruturada
    ├── exemplo-perguntas-contexto.md  Evidência das perguntas de contexto
    └── testes.md            Comandos e saídas reais dos testes
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
