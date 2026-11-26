import unicodedata
import re

#Palavras que fazem a vaga entrar (sem acento e minúsculas)
PALAVRAS_QUE_ENTRAM = {
    "fullstack", "junior", "react", "node",
    "python", "typescript", "javascript", "java",
}

#Palavras que não entram na vaga
PALAVRAS_BARRADAS = {"senior", "pleno", "especialista", "pl", "sn"}

def normalizar(texto):
    #Faz a verificação do dado que vem da internet
    if not texto:
        return""
    texto = texto.lower()
    #Verifica se a letra tem acento ou não
    texto = unicodedata.normalize("NFD", texto)
    #Mantem as letras e ignora caso venha com acentos
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")

def separar_palavras(texto):
    texto = normalizar(texto)
    #Pega as variações de full stack e junta em uma palavra só
    texto = texto.replace("full stack", "fullstack")
    texto = texto.replace("full-stack", "fullstack")
    return set(re.findall(r"\w+", texto)) 