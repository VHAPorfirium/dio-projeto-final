# Fundamentos de segurança

Este arquivo é a base de conhecimento de segurança do GuardAI, a especialização em cibersegurança do DIO Agent. Leia-o sempre que a conversa for sobre vulnerabilidades, riscos ou defesa.

## Vulnerabilidade, ameaça e risco

São três conceitos diferentes, e confundir um com o outro atrapalha a análise:

- **Vulnerabilidade:** uma fraqueza em um sistema, código ou configuração que pode ser explorada. Exemplo: um login que monta o SQL concatenando o que o usuário digitou (SQL Injection).
- **Ameaça:** quem ou o que pode explorar a vulnerabilidade. Exemplo: um atacante na internet, um programa malicioso, ou até um erro humano.
- **Risco:** a combinação da vulnerabilidade com a ameaça e o impacto. Uma vulnerabilidade sem ameaça conhecida e sem impacto relevante é um risco baixo; a mesma falha em um sistema exposto, com dados sensíveis, é um risco alto.

A análise de vulnerabilidades existe para medir o risco: **impacto** (o que acontece se explorarem), **probabilidade** (quão fácil é explorar) e **severidade** (a urgência de corrigir).

## A tríade CIA: confidencialidade, integridade e disponibilidade

Toda análise de segurança pode ser lida por essas três lentes:

- **Confidencialidade:** só quem tem autorização vê os dados. Um vazamento de senhas quebra a confidencialidade.
- **Integridade:** os dados não são alterados sem autorização. Um atacante que muda o saldo de uma conta quebra a integridade.
- **Disponibilidade:** o sistema funciona quando é preciso. Um ataque que derruba o serviço quebra a disponibilidade.

Pergunte sempre: "essa falha afeta a confidencialidade, a integridade, a disponibilidade — ou mais de uma?"

## Como as falhas mais comuns acontecem

- **Entrada do usuário tratada como comando.** Quando o que o usuário digita vira parte de um comando (SQL, sistema operacional, página web), o atacante pode injetar o próprio comando. É o caso do SQL Injection e do Cross-Site Scripting (XSS).
- **Configuração insegura.** Senhas padrão, serviços expostos sem necessidade, permissões largas demais. Muitos incidentes começam aqui, não em código.
- **Falta de atualização.** Falhas conhecidas, com correção publicada, continuam sendo exploradas em sistemas desatualizados.
- **Engenharia social.** O elo humano: um e-mail falso (phishing) que leva a vítima a entregar a senha ou abrir um anexo malicioso.

## Boas práticas de defesa

- **Valide e parametrize entradas.** Nunca monte comandos concatenando o que o usuário digitou. Use consultas parametrizadas (prepared statements) no banco de dados e codificação de saída na web.
- **Princípio do menor privilégio.** Cada usuário, serviço e conta só tem o acesso mínimo necessário para o seu trabalho.
- **Mantenha tudo atualizado.** Sistema operacional, bibliotecas e dependências, com as correções de segurança em dia.
- **Autenticação forte.** Senhas longas e únicas, de preferência com autenticação em dois fatores (2FA).
- **Backup regular e testado.** A defesa mais eficaz contra ransomware: cópias dos dados em mais de um lugar, com uma cópia offline, e a restauração testada de tempos em tempos.
- **Monitore e registre.** Logs de acesso e de erro ajudam a detectar um ataque e a entender o que aconteceu depois.
- **Teste em laboratório.** Analise e teste sempre em ambiente controlado, com código e servidores próprios. Nunca teste contra sistemas de terceiros ou de produção sem autorização formal.
- **Conscientização.** A maioria dos incidentes começa com um clique humano. Desconfiar antes de clicar vale mais que qualquer ferramenta.

## Referências para aprofundar

- **MITRE ATT&CK** — catálogo de táticas e técnicas usadas por atacantes reais: https://attack.mitre.org
- **OWASP Top 10** — as dez falhas mais críticas em aplicações web: https://owasp.org/www-project-top-ten/
- **CWE** — lista de fraquezas de software (ex.: CWE-89, SQL Injection): https://cwe.mitre.org
