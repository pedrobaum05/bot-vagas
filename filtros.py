import unicodedata

def normalizar(texto):
    #Faz a verificação do dado que vem da internet
    if not texto:
        return""
    texto = texto.lower()
    #Verifica se a letra tem acento ou não
    texto = unicodedata.normalize("NFD", texto)
    #Mantem as letras e ignora caso venha com acentos
    return "".join(c for c in texto if unicodedata.category(c) != "Mn")