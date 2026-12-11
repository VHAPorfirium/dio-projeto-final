# Testes dos exemplos — saídas reais

> Testes executados em laboratório local, em 11/12/2026, com Python 3.12.3, banco sqlite3 local (`examples/banco_teste.db`, criado na hora) e dados fictícios. Nada foi testado contra servidores reais ou de terceiros.

## Comandos executados

```bash
cd examples

# 1. Login normal no app vulnerável
python3 app-vulneravel.py --usuario admin --senha senha123

# 2. Injeção no app vulnerável
python3 app-vulneravel.py --usuario "' OR '1'='1' --" --senha qualquer

# 3. Login normal no app corrigido
python3 app-corrigido.py --usuario admin --senha senha123

# 4. Injeção no app corrigido
python3 app-corrigido.py --usuario "' OR '1'='1' --" --senha qualquer

# 5. Login com senha errada no app corrigido (controle negativo)
python3 app-corrigido.py --usuario admin --senha errada
```

## Saídas observadas

### 1. Login normal — app vulnerável

```
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = 'admin' AND senha = 'senha123'

✅ Login aceito! Bem-vindo(a), admin.
(Em um sistema real, um atacante teria entrado sem a senha.)
```

### 2. Injeção — app vulnerável (a falha)

```
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = '' OR '1'='1' --' AND senha = 'qualquer'

✅ Login aceito! Bem-vindo(a), admin.
(Em um sistema real, um atacante teria entrado sem a senha.)
```

O `--` comenta o resto da consulta, `'1'='1'` é sempre verdadeiro e o banco devolve o primeiro usuário. **O login foi burlado sem a senha.**

### 3. Login normal — app corrigido

```
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?  (valores enviados separados, como dados)

✅ Login aceito! Bem-vindo(a), admin.
```

### 4. Injeção — app corrigido (a mitigação)

```
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?  (valores enviados separados, como dados)

❌ Usuário ou senha incorretos.
```

A mesma entrada maliciosa foi tratada como dado e o login foi negado. **A falha foi mitigada.**

### 5. Login com senha errada — app corrigido (controle negativo)

```
[SQL executado] SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?  (valores enviados separados, como dados)

❌ Usuário ou senha incorretos.
```

## Observação honesta do teste

Na primeira tentativa, a entrada `' OR '1'='1` (sem o `--`) **não** burlou o login: como o `AND` tem precedência sobre o `OR` no SQL, a condição virou `usuario = '' OR ('1'='1' AND senha = 'qualquer')` — e a senha `qualquer` não existe, então nada foi devolvido. Foi preciso o `--` para comentar o resto da consulta. Esse detalhe ficou registrado aqui porque entender a precedência dos operadores faz parte do aprendizado — e porque um teste que não funciona de primeira também ensina.

## Resumo

| Teste | Resultado esperado | Resultado observado |
|-------|-------------------|---------------------|
| Login normal — vulnerável | Aceito | ✅ Aceito |
| Injeção — vulnerável | Burlado | ✅ Burlado (login como `admin`) |
| Login normal — corrigido | Aceito | ✅ Aceito |
| Injeção — corrigido | Negado | ✅ Negado |
| Senha errada — corrigido | Negado | ✅ Negado |
