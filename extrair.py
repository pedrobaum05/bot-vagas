import re

def extrair_local(titulo):
    achado = re.match(r"\s*\[([^\]]+)\]", titulo or "")
    return achado.group(1).strip() if achado else None

def extrair_empresa(titulo):
    partes = re.split(r"\s(?:na|@)\s", titulo or "")
    return partes[-1].strip() if len(partes) > 1 else None
