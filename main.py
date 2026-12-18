from fastapi import FastAPI, File, UploadFile, Header, Form
import json
from pathlib import Path
import pdfplumber
from pydantic import BaseModel
from agrupar import agrupar
from errors import error_400, error_502, error_401
from modelos import chamar_ollama, chamar_openai, chamar_gemini
from enum import Enum
import fitz

app = FastAPI()

class Provedores(str, Enum):
    OLLAMA = "ollama"
    OPENAI = "openai"
    GEMINI = "gemini"


class Saida(BaseModel):
    nivel: str
    competencia: str
    conhecimento: str
    evidencias: str

class Analise(BaseModel):
    competencias: list[Saida]

PROVEDORES = {
    Provedores.OLLAMA: chamar_ollama,
    Provedores.OPENAI: chamar_openai,
    Provedores.GEMINI: chamar_gemini,
}

CAMINHO_PROMPT = Path(__file__).parent / "prompt" / "System.txt"

@app.get("/")
def inicio():
    return {"mensagem": "ola"}

@app.get("/status")
def status():
    return {"status": "funcionando"}

@app.post("/analisar")
def Analisar(roadmap: UploadFile = File(...), 
             arquivos: list[UploadFile] = File(...),
             provedor: Provedores = Form(Provedores.OLLAMA),
             modelo: str = Form("gemma4:12b"),
             x_api_key: str = Header(None),):
    
    if provedor != Provedores.OLLAMA and not x_api_key:
        error_401("Falta a chave de API")
    try:
        entrada = json.load(roadmap.file)
    except json.JSONDecodeError:
        error_400("Roadmap não é um JSON válido")

    if "topics" not in entrada:
        error_400("Roadmap sem a chave 'topics'")
    
    documentos = ""
    for arquivo in arquivos:
        #com pdfplumber
        #with pdfplumber.open(arquivo.file) as pdf:
        #    text = "\n".join(p.extract_text() or "" for p in pdf.pages)

        #com pymupdf
        pdf_bytes = arquivo.file.read()
        with fitz.open(stream=pdf_bytes, filetype="pdf") as doc:
            text = "\n".join(p.get_text() for p in doc)
        if not text.strip():
            error_400(f"Sem texto presente em {arquivo.filename}")

        documentos += f"\n--- {arquivo.filename} ---\n{text}"
    

    system_prompt = CAMINHO_PROMPT.read_text(encoding="utf-8")
    resultado = []

    for bloco in entrada["topics"][:1]:
        print(bloco["target"])
        pedido = f"Documentos:{documentos}\n\nBloco do roadmap: {json.dumps(bloco, ensure_ascii=False)}"

        try:
            texto = PROVEDORES[provedor](system_prompt, pedido, modelo, x_api_key, Analise)
            dados = json.loads(texto)

        except Exception as erro:
            error_502(f"Falha no modelo no bloco {bloco['target']}: {erro}")
        resultado.extend(dados["competencias"])

    saida = agrupar(resultado)

    return {"competencias": saida}

