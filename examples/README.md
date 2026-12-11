# Exemplos — login vulnerável e corrigido

> ⚠️ **CÓDIGO DE LABORATÓRIO — SOMENTE PARA ESTUDO.** Nunca use o código vulnerável em produção, em sistemas reais ou contra servidores de terceiros. Os testes aqui usam apenas um banco sqlite3 local, na própria máquina, com dados fictícios.

## Os dois arquivos

| Arquivo | O que faz |
|---------|-----------|
| `app-vulneravel.py` | Login em Python + sqlite3 que monta o SQL **concatenando** o que o usuário digitou. É vulnerável a **SQL Injection**: a entrada `' OR '1'='1` burla o login sem a senha. |
| `app-corrigido.py` | O mesmo login, com **consulta parametrizada** (`?` + valores separados). A mesma entrada maliciosa é tratada como dado e o login é negado. |

Os dois criam na hora um banco local (`banco_teste.db`, nesta pasta) com dois usuários fictícios — `admin` / `senha123` e `aluno` / `dio2026` — só para o teste.

## Como rodar

```bash
cd examples

# 1. Login normal no app vulnerável (funciona)
python app-vulneravel.py --usuario admin --senha senha123

# 2. A falha: a injeção burla o login sem saber a senha
python app-vulneravel.py --usuario "' OR '1'='1' --" --senha qualquer

# 3. Login normal no app corrigido (funciona)
python app-corrigido.py --usuario admin --senha senha123

# 4. A correção: a mesma injeção é bloqueada
python app-corrigido.py --usuario "' OR '1'='1' --" --senha qualquer
```

## O que observar

No app vulnerável, o SQL executado mostra a entrada do usuário dentro do comando:

```sql
SELECT usuario FROM usuarios WHERE usuario = '' OR '1'='1' --' AND senha = 'qualquer'
```

O `--` comenta o resto da consulta, e como `'1'='1'` é sempre verdadeiro, o banco devolve um usuário e o login é aceito — sem a senha.

No app corrigido, o SQL é sempre o mesmo, e os valores vão separados, como dados:

```sql
SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?
```

O banco procura literalmente um usuário chamado `' OR '1'='1`, não encontra ninguém, e o login é negado.

## Onde está a análise

A análise completa, no formato estruturado da skill (Impacto, Probabilidade e Severidade), está em [`docs/exemplo-analise-app-py.md`](../docs/exemplo-analise-app-py.md), com os comandos e as saídas reais dos testes em [`docs/testes.md`](../docs/testes.md).
