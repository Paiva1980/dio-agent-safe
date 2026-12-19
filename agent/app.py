import hashlib
import hmac
import secrets
import sqlite3


_ALGORITMO_HASH = "pbkdf2_sha256"
_ITERACOES_HASH = 600_000
_TAMANHO_SALT = 16
_TAMANHO_HASH = 32


def gerar_hash_senha(senha: str) -> str:
    """Gera um hash PBKDF2 com salt aleatório para armazenamento."""
    salt = secrets.token_bytes(_TAMANHO_SALT)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
    )
    return f"{_ALGORITMO_HASH}${_ITERACOES_HASH}${salt.hex()}${digest.hex()}"


def verificar_senha(senha: str, hash_armazenado: str) -> bool:
    """Valida a senha sem comparar ou armazenar texto puro."""
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes, salt_hex, digest_hex = hash_armazenado.split("$")
        if algoritmo != _ALGORITMO_HASH or int(iteracoes) != _ITERACOES_HASH:
            return False
        salt = bytes.fromhex(salt_hex)
        digest_armazenado = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False

    if len(salt) != _TAMANHO_SALT or len(digest_armazenado) != _TAMANHO_HASH:
        return False

    digest_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, _ITERACOES_HASH
    )
    return hmac.compare_digest(digest_calculado, digest_armazenado)


def fazer_login(usuario: str, senha: str) -> str:
    conexao = sqlite3.connect("banco_de_dados.db")
    try:
        resultado = conexao.execute(
            "SELECT password_hash FROM usuarios "
            "WHERE username = ? LIMIT 1",
            (usuario,),
        ).fetchone()
    finally:
        conexao.close()

    permitido = resultado is not None and verificar_senha(senha, resultado[0])
    return "Acesso Permitido" if permitido else "Acesso Negado"
