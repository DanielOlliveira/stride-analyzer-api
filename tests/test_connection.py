from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),  # agora 2024-06-01
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

resp = client.chat.completions.create(
    model=os.getenv("AZURE_OPENAI_DEPLOYMENT"),  # stride-analyzer
    messages=[{"role": "user", "content": "Diga apenas: OK"}]
)

print(resp.choices[0].message.content)
