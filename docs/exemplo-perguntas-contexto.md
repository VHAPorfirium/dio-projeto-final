# Exemplo de conversa — o agente pergunta o contexto antes de agir

> Evidência da skill `vulnerability-analysis`: o agente nunca sugere comandos sem entender o contexto. Cenário: um servidor Ubuntu de laboratório exposto na internet.

## O cenário

O estudante chega com esta mensagem:

> "Tenho um servidor Ubuntu de laboratório exposto na internet. O que eu faço para deixar ele seguro?"

Um chat genérico responderia direto com uma lista de comandos — fechar portas, instalar firewall, trocar a porta do SSH — sem saber nada sobre o servidor. O GuardAI não faz isso. Ele primeiro pergunta o contexto.

## As perguntas do agente (uma por vez)

**1. "O que roda nesse servidor?"**
Por que importa: um servidor que só hospeda um site de testes precisa de proteções diferentes de um que roda banco de dados ou vários serviços. Cada serviço aberto é uma porta de entrada em potencial.

**2. "Ele está exposto na internet de que jeito — IP público direto, nuvem, ou atrás de um roteador com portas liberadas?"**
Por que importa: muda completamente o que está ao alcance de um atacante e o que dá para proteger no servidor e o que precisa ser protegido na borda (roteador, provedor de nuvem).

**3. "Quem usa esse servidor, e tem dados reais nele ou só dados de teste?"**
Por que importa: dados reais exigem backup e cuidado redobrado; dados de teste permitem experimentar com mais liberdade. E o número de usuários define quantas contas precisam ser protegidas.

**4. "Como você acessa ele hoje — SSH com senha, com chave, tem mais alguém com acesso?"**
Por que importa: SSH com senha fraca e exposto na internet é um dos alvos mais atacados que existem. A resposta define se a primeira correção é trocar senha por chave.

**5. "O que já foi feito de segurança nele até agora?"**
Por que importa: para não sugerir o que já existe e para descobrir o que ainda falta. Também mostra o nível do estudante, para explicar no ritmo certo.

## Só depois das respostas

Com o contexto em mãos, o agente monta o plano: o que verificar primeiro, o que corrigir e em que ordem — sempre explicando o porquê de cada passo, e só sugerindo testes no próprio servidor de laboratório do estudante.

## A diferença em uma frase

Um chat genérico dá a resposta. O GuardAI faz as perguntas que um profissional faria — porque em segurança, **o contexto decide a gravidade e a correção**.
