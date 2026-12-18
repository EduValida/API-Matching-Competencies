# API – Matching Competencies

[![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)]()
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)]()
[![License](https://img.shields.io/badge/license-MIT-green)]()

## Sobre o projeto

O **API – Matching Competencies** é uma demo da API que será utilizada pelo EduValida para fazer o match de competências entre docuemntos acadêmicos e trilhas formativas.

A proposta é utilizar modelos de linguagem (LLMs) para identificar similaridades entre os conteúdos acadêmicos e as competências profissionais, permitindo avaliar o nível de alinhamento entre eles.

## Objetivos

- Extrair competências e conteúdos de planos de ensino.
- Identificar competências presentes em trilhas formativas.
- Comparar os dois conjuntos de competências.
- Gerar uma saída com as conhecimentos presentes e faltantes, além da porcentagem da competência coberta pelo documento.


## Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/EduValida/API-Matching-Competencies.git
```

### 2. Acesse o diretório

```bash
cd API-Matching-Competencies
```

### 3. Crie um ambiente virtual

```bash
python3 -m venv venv
```

### 4. Ative o ambiente virtual

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Execute a aplicação

```bash
uvicorn main:app --reload
```

## Documentação da API

Caso seja utilizado FastAPI, a documentação interativa estará disponível em:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Exemplo de utilização

**Entrada:**
- Plano de ensino de uma disciplina.
- Trilha formativa de referência.
- Escolha do provedor e modelo (chave da API necessária caso modelo online seja escolhido).

**Processamento:**
- Extração do texto nos documentos.
- Envio do roadmap e documentos para LLM.
- Saída separada por competências, percentual coberto e conhecimentos faltantes e presentes.

**Saída esperada:**

```json
{
    "nivel": 20,
    "competencia": "Data Types",
    "status": 0,
    "conhecimento": [
        "Arrays"
    ],
    "evidencias": [
        "Cronograma: 'Vetores'. Vetores são a implementação básica de arrays em C."
    ],
    "faltantes": [
        "Type Conversion",
        "Type Qualifiers",
        "const",
        "volatile"
    ]
}
```

*Exemplo ilustrativo, não representa um resultado real.*
