import os
import requests
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")  # https://stride-sweden.openai.azure.com
deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")  # stride-analyzer
api_key = os.getenv("AZURE_OPENAI_API_KEY")

# Lista de versões comuns que podem estar ativas
api_versions = [
    "2024-04-18",
    "2024-05-01",
    "2024-06-01",
    "2024-07-01-preview",
    "2024-08-01-preview",
    "2024-09-01-preview"
]

headers = {
    "Content-Type": "application/json",
    "api-key": api_key
}

data = {
    "messages": [
        {"role": "user", "content": "Diga apenas: OK"}
    ]
}

for version in api_versions:
    url = f"{endpoint}/openai/deployments/{deployment}/chat/completions?api-version={version}"
    print(f"\n🔎 Testando versão {version} ...")
    resp = requests.post(url, headers=headers, json=data)
    print("Status:", resp.status_code)
    print("Resposta:", resp.text[:200], "...")
    if resp.status_code == 200:
        print(f"✅ Versão correta encontrada: {version}")
        break
