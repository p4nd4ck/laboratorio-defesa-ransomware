"""Simulador educacional e não destrutivo de criptografia de arquivos fictícios."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

ARQUIVOS_FICTICIOS = {
    "relatorio-ficticio.txt": "Relatório fictício criado apenas para o laboratório.\n",
    "planilha-ficticia.csv": "item,quantidade\nexemplo,10\n",
    "anotacoes-ficticias.md": "# Anotações fictícias\n\nConteúdo de estudo.\n",
}
MARCADOR = ".laboratorio-defesa-ransomware"
NOME_CHAVE = "chave-recuperacao.key"
NOME_MANIFESTO = "manifesto.json"


def diretorio_dados() -> Path:
    return Path(os.environ.get("LAB_DATA_DIR", "/lab-data")).resolve()


def sha256(conteudo: bytes) -> str:
    return hashlib.sha256(conteudo).hexdigest()


def exigir_laboratorio(base: Path) -> None:
    if not (base / MARCADOR).is_file():
        raise RuntimeError("Laboratório não preparado. Execute o comando preparar primeiro.")


def preparar(base: Path) -> None:
    amostras = base / "samples"
    amostras.mkdir(parents=True, exist_ok=True)
    manifesto: dict[str, str] = {}

    for nome, texto in ARQUIVOS_FICTICIOS.items():
        destino = amostras / nome
        conteudo = texto.encode("utf-8")
        if destino.exists() and destino.read_bytes() != conteudo:
            raise RuntimeError(f"Arquivo fictício já existe com conteúdo diferente: {nome}")
        destino.write_bytes(conteudo)
        manifesto[nome] = sha256(conteudo)

    (base / MARCADOR).write_text("laboratorio-defesa-ransomware\n", encoding="utf-8")
    (base / NOME_MANIFESTO).write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Laboratório preparado com {len(manifesto)} arquivos fictícios.")


def simular(base: Path) -> None:
    exigir_laboratorio(base)
    chave_path = base / NOME_CHAVE
    if chave_path.exists():
        raise RuntimeError("A simulação já foi executada neste volume.")

    chave = Fernet.generate_key()
    chave_path.write_bytes(chave)
    chave_path.chmod(0o600)
    fernet = Fernet(chave)

    destino_dir = base / "encrypted"
    destino_dir.mkdir(parents=True, exist_ok=True)
    for nome in ARQUIVOS_FICTICIOS:
        origem = base / "samples" / nome
        destino = destino_dir / f"{nome}.simulado"
        if destino.exists():
            raise RuntimeError(f"Cópia criptografada já existe: {destino.name}")
        destino.write_bytes(fernet.encrypt(origem.read_bytes()))

    aviso = (
        "SIMULAÇÃO EDUCACIONAL\n"
        "Cópias fictícias foram criptografadas neste volume de laboratório.\n"
        "Os arquivos originais fictícios foram preservados.\n"
    )
    (base / "AVISO-SIMULACAO.txt").write_text(aviso, encoding="utf-8")
    print("Cópias fictícias criptografadas. Originais preservados.")


def recuperar(base: Path) -> None:
    exigir_laboratorio(base)
    chave_path = base / NOME_CHAVE
    manifesto_path = base / NOME_MANIFESTO
    if not chave_path.is_file() or not manifesto_path.is_file():
        raise RuntimeError("Chave ou manifesto não encontrado. Execute preparar e simular primeiro.")

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    fernet = Fernet(chave_path.read_bytes())
    destino_dir = base / "recovered"
    destino_dir.mkdir(parents=True, exist_ok=True)

    for nome in ARQUIVOS_FICTICIOS:
        origem = base / "encrypted" / f"{nome}.simulado"
        destino = destino_dir / nome
        if destino.exists():
            raise RuntimeError(f"Arquivo recuperado já existe: {nome}")
        try:
            conteudo = fernet.decrypt(origem.read_bytes())
        except InvalidToken as erro:
            raise RuntimeError(f"Não foi possível recuperar {nome}: chave inválida ou dado alterado.") from erro
        if sha256(conteudo) != manifesto.get(nome):
            raise RuntimeError(f"Hash divergente após recuperar {nome}.")
        destino.write_bytes(conteudo)

    print("Arquivos fictícios recuperados e hashes conferidos.")


def status(base: Path) -> None:
    print(f"Diretório do laboratório: {base}")
    for pasta in ("samples", "encrypted", "recovered"):
        caminho = base / pasta
        quantidade = len([item for item in caminho.iterdir() if item.is_file()]) if caminho.is_dir() else 0
        print(f"- {pasta}: {quantidade} arquivo(s)")
    print(f"- chave presente: {'sim' if (base / NOME_CHAVE).is_file() else 'não'}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Laboratório educacional de defesa contra ransomware.")
    parser.add_argument("comando", choices=("preparar", "simular", "recuperar", "status"))
    args = parser.parse_args(argv)
    base = diretorio_dados()

    try:
        if args.comando == "preparar":
            preparar(base)
        elif args.comando == "simular":
            simular(base)
        elif args.comando == "recuperar":
            recuperar(base)
        else:
            status(base)
    except (OSError, RuntimeError, ValueError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
