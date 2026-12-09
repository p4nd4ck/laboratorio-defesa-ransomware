# Laboratório de Defesa contra Ransomware

Projeto educacional para estudar, em ambiente isolado, como arquivos podem ser criptografados, recuperados com uma chave e verificados por integridade — com foco principal em prevenção, backup e resposta.

> **Status:** projeto pronto para execução. Resultados e evidências devem ser preenchidos somente depois da execução real.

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

## Estrutura

```text
.
├── docs/
│   ├── 01-visao-geral-e-seguranca.md
│   ├── 02-execucao-docker.md
│   ├── 03-recuperacao-e-integridade.md
│   └── 04-defesa-e-backup.md
├── evidencias/
│   ├── README.md
│   └── modelo-registro.md
├── src/
│   ├── __init__.py
│   ├── defesa.py
│   └── simulador.py
├── tests/
│   └── test_simulador.py
├── Dockerfile
├── requirements.txt
├── SECURITY.md
└── README.md
```

## Autor

Vitor Emanuel de Souza

## Licença

MIT. Veja [`LICENSE`](LICENSE).
