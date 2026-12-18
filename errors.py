from fastapi import HTTPException

def error_400(mensagem):
    raise HTTPException(status_code=400, detail=mensagem)

def error_502(mensagem):
    raise HTTPException(status_code=502, detail=mensagem)

def error_401(mensagem):
    raise HTTPException(status_code=401, detail=mensagem)