# Laboratório de Defesa contra Ransomware

Projeto educacional para estudar, em ambiente isolado, como arquivos podem ser criptografados, recuperados com uma chave e verificados por integridade — com foco principal em prevenção, backup e resposta.

> **Status:** laboratório e testes executados em 09/12/2026. Veja o registro em [`evidencias/registro-execucao.md`](evidencias/registro-execucao.md).

## O que este laboratório faz

- cria três arquivos fictícios em uma pasta exclusiva do laboratório;
- gera uma chave local de recuperação;
- produz cópias criptografadas desses arquivos com Fernet;
- mantém os originais fictícios intactos;
- recupera as cópias em outra pasta usando a chave;
- compara hashes SHA-256 antes e depois;
- documenta controles de backup, menor privilégio e resposta a incidentes.

## O que ele não faz

- não procura arquivos pessoais;
- não percorre diretórios do computador;
- não apaga os arquivos originais;
- não se propaga pela rede;
- não captura teclas;
- não envia dados para servidores;
- não deve ser usado fora do ambiente de estudo.

## Execução recomendada

Use Docker em um notebook ou desktop. O contêiner roda sem rede, com sistema de arquivos somente leitura, usuário sem privilégios e um volume dedicado somente aos dados fictícios.

Veja [`docs/02-execucao-docker.md`](docs/02-execucao-docker.md).

## Resultado validado

Na execução registrada em 09/12/2026, com Docker Desktop no Windows:

- foram preparados 3 arquivos fictícios;
- foram geradas 3 cópias criptografadas, com os originais preservados;
- os 3 arquivos foram recuperados e os hashes foram conferidos;
- os 2 testes automatizados foram aprovados.

## Estrutura

```text
.
├── docs/
│   ├── 01-visao-geral-e-seguranca.md
│   ├── 02-execucao-docker.md
│   ├── 03-recuperacao-e-integridade.md
│   └── 04-defesa-e-backup.md
├── evidencias/
│   └── registro-execucao.md
├── src/
│   ├── __init__.py
│   ├── defesa.py
│   └── simulador.py
├── tests/
│   └── test_simulador.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Autor

Vitor Emanuel de Souza

