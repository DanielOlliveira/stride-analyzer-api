import os
import base64
import json
import re
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

app = FastAPI(title="STRIDE Threat Analyzer - MVP")

# Cliente Azure OpenAI
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version="2024-06-01",  # versão obrigatória
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

SYSTEM_PROMPT = """
Você é um analista de segurança sênior especializado em STRIDE. Sua tarefa é analisar diagramas de sistemas e identificar ameaças de segurança.

⚠️ IMPORTANTE:
Responda EXCLUSIVAMENTE com um array JSON válido, sem explicações, sem texto fora do JSON. O JSON deve conter objetos com os seguintes campos:

[
  {
    "id": "TH-001",
    "title": "Título da ameaça",
    "category": "spoofing|tampering|repudiation|information_disclosure|denial_of_service|elevation_of_privilege",
    "description": "Descrição breve da ameaça",
    "impact": "Impacto potencial",
    "recommendations": ["Mitigação 1", "Mitigação 2"]
  }
]

Se não conseguir identificar ameaças, retorne um array vazio: []
Não inclua nenhum texto fora do JSON.
"""

@app.post("/analyze")
async def analyze(image: UploadFile = File(...)):
    img_bytes = await image.read()
    img_b64 = base64.b64encode(img_bytes).decode("utf-8")

    # Detecta automaticamente se é PNG ou JPG
    ext = image.filename.split(".")[-1].lower()
    mime = "jpeg" if ext in ["jpg", "jpeg"] else "png"
    img_url = f"data:image/{mime};base64,{img_b64}"

    response = client.chat.completions.create(
        model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Analise este diagrama e retorne ameaças STRIDE em JSON."},
                    {"type": "image_url", "image_url": {"url": img_url}}
                ]
            }
        ]
    )

    raw_content = response.choices[0].message.content
    print("DEBUG - Resposta bruta do Azure:", raw_content)

    try:
        threats = json.loads(raw_content)
        return JSONResponse(content=threats)
    except json.JSONDecodeError:
        print("⚠️ JSON inválido recebido do modelo. Tentando extrair JSON parcial...")

        # Tenta extrair o primeiro array JSON usando regex
        match = re.search(r"\[\s*{.*?}\s*\]", raw_content, re.DOTALL)
        if match:
            try:
                threats = json.loads(match.group())
                return JSONResponse(content=threats)
            except json.JSONDecodeError:
                print("⚠️ Mesmo o trecho extraído não é JSON válido.")

        return JSONResponse(
            content={
                "error": "Resposta não é JSON válido",
                "raw": raw_content
            },
            status_code=200
        )