"""Verificações simples para estudo de backup e recuperação."""

from __future__ import annotations

import hashlib
from pathlib import Path


def hash_arquivo(caminho: Path) -> str:
    digest = hashlib.sha256()
    with caminho.open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(8192), b""):
            digest.update(bloco)
    return digest.hexdigest()


def arquivos_iguais(original: Path, restaurado: Path) -> bool:
    return original.is_file() and restaurado.is_file() and hash_arquivo(original) == hash_arquivo(restaurado)
