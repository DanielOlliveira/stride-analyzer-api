# STRIDE Threat Analyzer API

Uma API inteligente que analisa diagramas de arquitetura de sistemas e identifica ameaças de segurança com base no modelo STRIDE, utilizando o poder do Azure OpenAI.

---

## Visão Geral

Este projeto permite que você envie uma imagem de um diagrama de sistema (como arquitetura de microserviços) e receba uma análise automática das possíveis ameaças de segurança, categorizadas segundo o modelo STRIDE:

- **S**poofing  
- **T**ampering  
- **R**epudiation  
- **I**nformation Disclosure  
- **D**enial of Service  
- **E**levation of Privilege

---

## Tecnologias Utilizadas

- [FastAPI](https://fastapi.tiangolo.com/)  
- [Azure OpenAI](https://learn.microsoft.com/azure/cognitive-services/openai/overview)  
- [Python 3.10+](https://www.python.org/)  
- [Uvicorn](https://www.uvicorn.org/)  
- [dotenv](https://pypi.org/project/python-dotenv/)

---

## Estrutura do Projeto

stride-analyzer/ 
├── .env.example 
├── .gitignore
├── app.py
├── README.md  
├── requirements.txt
├── test_connection
├── test_connection_requests
└── samples/ 
└── microservices-diagram.png
└── tests/
└── test_connection.py
└── test_connection_requests.py`


---

## ⚙️ Instalação e Execução

1. Clone o repositório:

```bash
git clone https://github.com/seu-usuario/stride-analyzer.git
cd stride-analyzer

2. Crie e ative um ambiente virtual:

python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows

3. Instale as dependências:

pip install -r requirements.txt

4. Configure o arquivo .env com suas credenciais do Azure OpenAI:

AZURE_OPENAI_API_KEY=your-api-key
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=your-deployment-name
AZURE_OPENAI_API_VERSION=2024-06-01

5. Inicie o servidor:

uvicorn app:app --reload

6. Acesse a interface Swagger UI:

http://127.0.0.1:8000/docs


Exemplo de Imagem para Teste
Use o arquivo samples/microservices-diagram para testar a API. Essa imagem representa uma arquitetura de microserviços com
frontend, API Gateway, serviços independentes e bancos de dados.

Como Testar
Via Swagger UI
Acesse http://127.0.0.1:8000/docs

Vá até o endpoint POST /analyze

Faça o upload da imagem samples/microservices-diagram.png

Execute e aguarde a resposta


Exemplo de Resposta JSON

[
  {
    "id": "TH-001",
    "title": "Spoofing de identidade no AuthService",
    "category": "spoofing",
    "description": "Um invasor pode se passar por um usuário legítimo ao acessar o serviço de autenticação.",
    "impact": "Acesso não autorizado a dados sensíveis.",
    "recommendations": [
      "Implementar autenticação multifator",
      "Validar tokens de sessão com expiração"
    ]
  },
  ...
]


Limites da Azure OpenAI
Usuários com plano gratuito podem enfrentar erros 429 RateLimitError. Se isso ocorrer:

Espere 60 segundos e tente novamente

Solicite aumento de cota: https://aka.ms/oai/quotaincrease

Faça upgrade para plano pago: https://aka.ms/429TrialUpgrade


Licença
Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e contribuir!




