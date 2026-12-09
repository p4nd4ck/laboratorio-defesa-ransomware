# Registro de execução

- Data: 09/12/2026
- Ambiente: Windows, Docker Desktop e WSL 2
- Imagem: `laboratorio-defesa-ransomware:1.0`
- Volume: `laboratorio-defesa-ransomware-data`

## Preparação

Resultado observado:

```text
Laboratório preparado com 3 arquivos fictícios.
```

## Simulação

Resultado observado:

```text
Cópias fictícias criptografadas. Originais preservados.
```

Estado após a simulação:

```text
Diretório do laboratório: /lab-data
- samples: 3 arquivo(s)
- encrypted: 3 arquivo(s)
- recovered: 0 arquivo(s)
- chave presente: sim
```

## Recuperação

Resultado observado:

```text
Arquivos fictícios recuperados e hashes conferidos.
```

Estado após a recuperação:

```text
Diretório do laboratório: /lab-data
- samples: 3 arquivo(s)
- encrypted: 3 arquivo(s)
- recovered: 3 arquivo(s)
- chave presente: sim
```

## Testes automatizados

Os testes foram executados dentro do contêiner, com uma pasta temporária isolada em memória. Resultado: 2 testes executados e aprovados (`OK`).

## Aprendizado

A simulação mostrou a importância de manter backups separados, proteger as chaves de recuperação e conferir a integridade dos arquivos restaurados com hashes. Também reforçou o valor de executar estudos de segurança em ambiente isolado, sem rede e somente com dados fictícios.
