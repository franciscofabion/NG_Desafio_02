Desafio 2 – Consulta de sequência e envio por e-mail

O projeto simula a leitura do último ID de uma tabela de controle e envia o resultado por e-mail. A base é simulada com SQLite em memória e o envio usa variáveis de ambiente com senha de app do Gmail.

O que o script faz:

Cria uma tabela simples em SQLite

Insere registros de teste

Obtém o maior ID

Envia o valor por e-mail

Usa variáveis de ambiente para manter a senha segura

Arquivo principal:
consulta_enviar.py cria a base temporária, lê o último ID e envia o e-mail.

Como executar:
python3 consulta_enviar.py

Se tudo estiver certo, você verá:
Último ID obtido: 2
E-mail enviado com sucesso

Importante:
A senha de app do Gmail não deve ter espaço.
O arquivo .env não deve ser enviado ao GitHub.
Adicione .env ao .gitignore.

Requisitos:
Python 3
Bibliotecas padrão
Senha de app do Gmail
