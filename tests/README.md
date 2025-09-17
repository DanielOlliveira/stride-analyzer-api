# Testes do STRIDE Threat Analyzer

Esta pasta contém scripts de teste para validar a funcionalidade da API `stride-analyzer`. Os testes são úteis para garantir que a aplicação esteja conectando corretamente com o modelo Azure OpenAI e que os endpoints estejam operacionais.

---

## Conteúdo

| Arquivo | Descrição |
|--------|-----------|
| `test_connection.py` | Verifica se a conexão com o modelo Azure OpenAI está funcionando corretamente |
| `test_connection_requests.py` | Simula uma requisição ao endpoint `/analyze` com uma imagem de exemplo e valida a resposta |

---

## Como executar os testes

1. Certifique-se de que o ambiente virtual está ativado:

```bash
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

Execute os testes manualmente com Python:

python tests/test_connection.py
python tests/test_connection_requests.py

Pré-requisitos
O arquivo .env deve estar corretamente configurado com suas credenciais Azure OpenAI

O servidor FastAPI (app.py) deve estar rodando localmente em http://127.0.0.1:8000

A imagem de exemplo deve estar disponível em samples/microservices-diagram.png
