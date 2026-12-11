#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
CÓDIGO DE LABORATÓRIO — VERSÃO CORRIGIDA. EXEMPLO DE BOA PRÁTICA.
================================================================================
Exemplo do projeto GuardAI (DIO + Santander): o mesmo login de
app-vulneravel.py, mas com CONSULTA PARAMETRIZADA.

A correção: o SQL é enviado ao banco com marcadores de posição ("?") e os
valores digitados vão separados, como DADOS — nunca como parte do comando.
Assim, mesmo que o usuário digite `' OR '1'='1`, o banco procura
literalmente um usuário com esse nome, não encontra, e o login é negado.

Uso em laboratório (banco local, dados fictícios):
    python app-corrigido.py
    python app-corrigido.py --usuario "' OR '1'='1' --" --senha qualquer

A análise completa está em docs/exemplo-analise-app-py.md.
================================================================================
"""

import argparse
import sqlite3
from pathlib import Path

# Banco local, criado na hora, com dados FICTÍCIOS. Nada sai desta pasta.
BANCO = Path(__file__).resolve().parent / "banco_teste.db"


def criar_banco():
    """Cria o banco local com um usuário de teste fictício."""
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    cursor.execute("DROP TABLE IF EXISTS usuarios")
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT, senha TEXT)"
    )
    # Dados fictícios, só para o laboratório.
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES ('admin', 'senha123')"
    )
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES ('aluno', 'dio2026')"
    )
    conexao.commit()
    conexao.close()


def login_corrigido(usuario, senha):
    """Login CORRIGIDO: consulta parametrizada.

    Os "?" são marcadores de posição. O sqlite3 envia o comando e os
    valores separadamente, então o que o usuário digitou é sempre tratado
    como dado — nunca como SQL.
    """
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    consulta = "SELECT usuario FROM usuarios WHERE usuario = ? AND senha = ?"
    print(f"[SQL executado] {consulta}  (valores enviados separados, como dados)")
    cursor.execute(consulta, (usuario, senha))
    resultado = cursor.fetchone()
    conexao.close()
    return resultado


def main():
    parser = argparse.ArgumentParser(
        description="Login de laboratório — versão CORRIGIDA (consulta parametrizada)."
    )
    parser.add_argument("--usuario", help="nome de usuário")
    parser.add_argument("--senha", help="senha")
    args = parser.parse_args()

    criar_banco()

    usuario = args.usuario or input("Usuário: ")
    senha = args.senha or input("Senha: ")

    resultado = login_corrigido(usuario, senha)
    if resultado:
        print(f"\n✅ Login aceito! Bem-vindo(a), {resultado[0]}.")
    else:
        print("\n❌ Usuário ou senha incorretos.")


if __name__ == "__main__":
    main()
