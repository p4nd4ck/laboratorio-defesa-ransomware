# Recuperação e integridade

## Como a recuperação funciona

1. O comando `preparar` cria os arquivos fictícios e registra seus hashes SHA-256 em um manifesto.
2. O comando `simular` gera uma chave Fernet e cria cópias criptografadas com extensão `.simulado`.
3. O comando `recuperar` lê a chave do volume, descriptografa as cópias e grava os resultados em `recovered/`.
4. Cada arquivo recuperado é comparado com o hash registrado no manifesto.

## Por que verificar hashes?

O hash ajuda a confirmar se o conteúdo recuperado é igual ao conteúdo original fictício. Ele não substitui backup, antivírus ou investigação de incidente.

## Registro

Preencha após executar:

- Arquivos preparados:
- Arquivos criptografados:
- Arquivos recuperados:
- Hashes conferidos:
- Divergências encontradas:
- Arquivo de evidência:
