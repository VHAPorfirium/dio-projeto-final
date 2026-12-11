#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
CÓDIGO DE LABORATÓRIO — SOMENTE PARA ESTUDO. NUNCA USE EM PRODUÇÃO.
================================================================================
Exemplo do projeto GuardAI (DIO + Santander): um login em Python + sqlite3
que monta a consulta SQL CONCATENANDO o que o usuário digitou.

Isso é propositalmente VULNERÁVEL a SQL Injection: o que o usuário digita
vira parte do comando SQL, então um atacante pode injetar o próprio SQL
e burlar o login sem saber a senha.

Uso em laboratório (banco local, dados fictícios):
    python app-vulneravel.py
    python app-vulneravel.py --usuario "' OR '1'='1' --" --senha qualquer

A versão corrigida está em app-corrigido.py (consulta parametrizada).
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


def login_vulneravel(usuario, senha):
    """Login VULNERÁVEL: monta o SQL concatenando a entrada do usuário.

    O problema está aqui: usuario e senha entram direto na string do SQL.
    O banco não distingue o que é comando do que é dado digitado.
    """
    conexao = sqlite3.connect(BANCO)
    cursor = conexao.cursor()
    consulta = (
        f"SELECT usuario FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    print(f"[SQL executado] {consulta}")
    cursor.execute(consulta)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado


def main():
    parser = argparse.ArgumentParser(
        description="Login de laboratório — versão VULNERÁVEL a SQL Injection."
    )
    parser.add_argument("--usuario", help="nome de usuário")
    parser.add_argument("--senha", help="senha")
    args = parser.parse_args()

    criar_banco()

    usuario = args.usuario or input("Usuário: ")
    senha = args.senha or input("Senha: ")

    resultado = login_vulneravel(usuario, senha)
    if resultado:
        print(f"\n✅ Login aceito! Bem-vindo(a), {resultado[0]}.")
        print("(Em um sistema real, um atacante teria entrado sem a senha.)")
    else:
        print("\n❌ Usuário ou senha incorretos.")


if __name__ == "__main__":
    main()
