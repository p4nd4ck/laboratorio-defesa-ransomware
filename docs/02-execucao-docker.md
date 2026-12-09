# Execução com Docker

## 1. Construir a imagem

Na pasta do projeto:

```bash
docker build -t laboratorio-defesa-ransomware:1.0 .
```

## 2. Criar o volume

```bash
docker volume create laboratorio-defesa-ransomware-data
```

## 3. Preparar os arquivos fictícios

```bash
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit 64 --memory 256m -v laboratorio-defesa-ransomware-data:/lab-data laboratorio-defesa-ransomware:1.0 preparar
```

## 4. Gerar as cópias criptografadas

```bash
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit 64 --memory 256m -v laboratorio-defesa-ransomware-data:/lab-data laboratorio-defesa-ransomware:1.0 simular
```

## 5. Consultar o estado

```bash
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges -v laboratorio-defesa-ransomware-data:/lab-data laboratorio-defesa-ransomware:1.0 status
```

## 6. Recuperar

A chave fica no volume do laboratório para fins didáticos. Em um cenário real, chaves e backups precisam de proteção e separação adequadas.

```bash
docker run --rm --network none --read-only --cap-drop ALL --security-opt no-new-privileges --pids-limit 64 --memory 256m -v laboratorio-defesa-ransomware-data:/lab-data laboratorio-defesa-ransomware:1.0 recuperar
```

## Limpeza opcional

Remova o volume somente quando não precisar mais das evidências do laboratório:

```bash
docker volume rm laboratorio-defesa-ransomware-data
```

## Testes automatizados

Na pasta do projeto, execute os testes dentro do contêiner:

```powershell
docker run --rm --network none --read-only --tmpfs /tmp:rw,noexec,nosuid,size=64m --cap-drop ALL --security-opt no-new-privileges -v "${PWD}:/workspace:ro" -w /workspace --entrypoint python laboratorio-defesa-ransomware:1.0 -m unittest discover -s tests -v
```
