import unicodedata
import re

#Palavras que fazem a vaga entrar (sem acento e minúsculas)
PALAVRAS_QUE_ENTRAM = {
    "fullstack", "junior", "jr", "react", "node", "backend",
    "python", "typescript", "javascript", "java", "pm",
}

#Palavras que não entram na vaga
PALAVRAS_BARRADAS = {"senior", "sr", "pleno", "especialista", "pl", "sn"}

def normalizar(texto):
    #Faz a verificação do dado que vem da internet
    if not texto:
        return""
    texto = texto.lower()
    #Verifica se a letra tem acento ou não
    texto = unicodedata.normalize("NFD", texto)
    #Mantem as letras e ignora caso venha com acentos
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")

VARIACOES = {
    "full stack": "fullstack",
    "full-stack": "fullstack",
    "back-end": "backend",
    "back end": "backend",
    "Back-end": "backend",
    "node.js": "node",
    "nodejs": "node",
    "react.js": "react",
    "reactjs": "react",
    "product manager": "pm",
    "gerente de produto": "pm",
}

def separar_palavras(texto):
    texto = normalizar(texto)
    for variacao, padrao in VARIACOES.items():
        texto = texto.replace(variacao, padrao)
    return set(re.findall(r"\w+", texto)) 

def vaga_passa_no_filtro(ficha):
    #.get e "or" protege os campos caso vier sem dados da internet (vazio)
    texto = f"{ficha.get('titulo') or ''} {ficha.get('nivel') or ''}"
    palavras = separar_palavras(texto)

    # "&" mostra as palavras que existem nos dois SETS (interseção)
    if palavras & PALAVRAS_BARRADAS:
        return False
    return bool(palavras & PALAVRAS_QUE_ENTRAM)