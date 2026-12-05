import hashlib
import hmac
import logging
import secrets
import sqlite3
from contextlib import closing

_ITERACOES_PBKDF2 = 600_000
_TAMANHO_SAL = 16
_TAMANHO_HASH = 32


def gerar_hash_senha(senha):
    """Gera um hash PBKDF2 para armazenar em usuarios.senha_hash."""
    if not isinstance(senha, str):
        raise TypeError("A senha deve ser texto.")

    sal = secrets.token_bytes(_TAMANHO_SAL)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, _ITERACOES_PBKDF2
    )
    return f"pbkdf2_sha256${_ITERACOES_PBKDF2}${sal.hex()}${derivado.hex()}"


def _verificar_hash_senha(senha, hash_armazenado):
    if not isinstance(hash_armazenado, str) or len(hash_armazenado) > 128:
        return False

    try:
        algoritmo, iteracoes, sal_hex, derivado_hex = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256" or iteracoes != str(_ITERACOES_PBKDF2):
            return False

        sal = bytes.fromhex(sal_hex)
        derivado_armazenado = bytes.fromhex(derivado_hex)
        if len(sal) != _TAMANHO_SAL or len(derivado_armazenado) != _TAMANHO_HASH:
            return False

        derivado_calculado = hashlib.pbkdf2_hmac(
            "sha256", senha.encode("utf-8"), sal, _ITERACOES_PBKDF2
        )
    except (ValueError, TypeError):
        return False

    return hmac.compare_digest(derivado_calculado, derivado_armazenado)


# Mantém o custo de verificação semelhante quando o usuário não existe.
_HASH_DUMMY = gerar_hash_senha(secrets.token_urlsafe(32))


def fazer_login(usuario, senha, caminho_banco="banco_de_dados.db"):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso negado!"

    try:
        with closing(sqlite3.connect(caminho_banco)) as conexao:
            resultado = conexao.execute(
                "SELECT senha_hash FROM usuarios WHERE usuario = ?",
                (usuario,),
            ).fetchone()
    except sqlite3.Error:
        logging.exception("Falha no banco de dados durante a autenticação.")
        return "Não foi possível autenticar no momento."

    if resultado is None:
        _verificar_hash_senha(senha, _HASH_DUMMY)
        return "Acesso negado!"

    if _verificar_hash_senha(senha, resultado[0]):
        return "Autenticação bem-sucedida!"
    return "Acesso negado!"
