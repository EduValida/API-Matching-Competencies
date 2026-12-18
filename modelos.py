from openai import OpenAI
from google import genai
from google.genai import types
from ollama import chat
from pydantic import BaseModel


def chamar_ollama(system_prompt, pedido, modelo, chave, formato):
    resposta = chat(
        model=modelo,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": pedido},    
        ],
        keep_alive="1h",
        format=formato.model_json_schema(),
        options={"num_ctx": 16384, "temperature": 0},
    )

    print(resposta.prompt_eval_duration / 1e9, "s lendo")
    print(resposta.eval_duration / 1e9, "s escrevendo")
    return resposta.message.content

def chamar_openai(system_prompt, pedido, modelo, chave, formato):
    client = OpenAI(api_key=chave)
    resposta = client.chat.completions.parse(
        model=modelo,
        reasoning={"effort": "low"},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": pedido},    
        ],
        response_format=formato,
    )

    return resposta.choices[0].message.content

def chamar_gemini(system_prompt, pedido, modelo, chave, formato):
    client = genai.Client(api_key=chave)
    resposta = client.models.generate_content(
        model=modelo,
        generation_config={"thinking_level": "low"},
        contents=pedido,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,           
            response_mime_type="application/json",
            response_schema=formato,
        ),
    )

    return resposta.text
            