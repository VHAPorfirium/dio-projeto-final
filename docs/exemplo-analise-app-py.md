# Exemplo de análise — SQL Injection no login (`app.py`)

> Evidência da skill `vulnerability-analysis` em ação. Análise feita sobre o código de laboratório em [`examples/app-vulneravel.py`](../examples/app-vulneravel.py), com banco sqlite3 local e dados fictícios. Os testes e as saídas reais estão em [`docs/testes.md`](testes.md).

## 1. Contexto

Antes de analisar, o agente perguntou o contexto — e as respostas foram:

- **O que é o sistema?** Um app de login simples em Python + sqlite3, feito para o laboratório do bootcamp.
- **Onde ele roda?** Na máquina do estudante, com banco local. Não está exposto na internet.
- **Quem usa?** Só o estudante, em ambiente de estudo.
- **Que dados estão envolvidos?** Dados fictícios de teste (`admin` / `senha123`).
- **O que ele quer descobrir?** Confirmar se o login tem SQL Injection e aprender a corrigir.

## 2. A vulnerabilidade

**SQL Injection (CWE-89)** no login. O código monta a consulta SQL concatenando o que o usuário digitou:

```python
consulta = (
    f"SELECT usuario FROM usuarios "
    f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
)
```

A causa raiz: o que o usuário digita vira **parte do comando SQL**. O banco de dados não distingue o que é comando do que é dado — então um atacante pode injetar o próprio SQL.

## 3. Avaliação de risco (formato padrão da skill)

| Dimensão | Avaliação | Justificativa |
|----------|-----------|---------------|
| **Impacto** | Alto | Quem explora entra como qualquer usuário, sem saber a senha — incluindo o `admin`. Em um sistema real, isso seria acesso total à aplicação e aos dados. |
| **Probabilidade** | Alta | A exploração precisa só de uma frase digitada no campo de usuário. Não precisa de ferramenta especial nem de acesso interno. |
| **Severidade** | **Crítica** | Impacto alto e probabilidade alta, com exploração trivial. Correção urgente. |

## 4. Como a exploração funciona

O atacante digita no campo de usuário:

```
' OR '1'='1' --
```

O SQL montado fica:

```sql
SELECT usuario FROM usuarios WHERE usuario = '' OR '1'='1' --' AND senha = 'qualquer'
```

O `--` comenta o resto da consulta e `'1'='1'` é sempre verdadeiro, então o banco devolve o primeiro usuário da tabela e o login é aceito — sem a senha.

**Teste real (laboratório):**

```
$ python3 app-vulneravel.py --usuario "' OR '1'='1' --" --senha qualquer
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = '' OR '1'='1' --' AND senha = 'qualquer'

✅ Login aceito! Bem-vindo(a), admin.
```

Detalhe aprendido no teste: a entrada `' OR '1'='1` **sem** o `--` não funcionou, porque o `AND` tem precedência sobre o `OR` no SQL. Entender a precedência dos operadores faz parte do aprendizado. Os detalhes estão em [`docs/testes.md`](testes.md).

## 5. MITRE ATT&CK

**T1190 — Exploit Public-Facing Application.** A técnica descreve a exploração de uma aplicação exposta para obter acesso inicial. Aqui, a "aplicação exposta" é a tela de login, e a exploração é a injeção de SQL nela. Em um sistema real exposto na internet, seria a porta de entrada do atacante.

## 6. A correção

O princípio: **separar dado de comando**. Em vez de montar o SQL com concatenação, usa-se uma **consulta parametrizada**: o comando vai com marcadores de posição (`?`) e os valores digitados vão separados, como dados — nunca como parte do SQL.

```python
consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
cursor.execute(consulta, (usuario, senha))
```

A versão corrigida está em [`examples/app-corrigido.py`](../examples/app-corrigido.py). O que **não** resolve: tentar "limpar" a entrada com uma lista de palavras proibidas. A parametrização é a correção certa.

## 7. Nova varredura — validação da mitigação

Após a correção, a mesma entrada maliciosa foi testada de novo no app corrigido:

```
$ python3 app-corrigido.py --usuario "' OR '1'='1' --" --senha qualquer
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?  (valores enviados separados, como dados)

❌ Usuário ou senha incorretos.
```

E o login legítimo continua funcionando:

```
$ python3 app-corrigido.py --usuario admin --senha senha123
✅ Login aceito! Bem-vindo(a), admin.
```

**Resultado: SQL Injection mitigado.** A entrada maliciosa é tratada como dado, o login é negado e o uso normal não foi quebrado.
