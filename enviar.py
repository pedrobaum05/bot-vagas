import os

import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("ALLOWED_CHAT_ID")

#Só vai ser enviado se começar com esse endereço
DOMINIOS_PERMITIDOS = ["https://github.com/"]

def link_e_seguro(link):
    #Caso não tenha link. não vai ser enviado
    if not link:
        return False

    #Verifica o começo do link/endereço
    for dominio in DOMINIOS_PERMITIDOS:
        if link.startswith(dominio):
            return True

    return False      

def enviar_texto(texto):
    # Caso falte o TOKEN & CHAT_ID, não funciona
    if not TOKEN or not CHAT_ID:
        print("Faltou TELEGRAM_TOKEN ou ALLOWED_CHAT_ID no .env")
        return False

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    try:
        resposta = requests.post(
            url,
            data={"chat_id": CHAT_ID, "text": texto},
            timeout=10, #Desiste depois de 10s
        )
    except requests.RequestException:
        print("Erro de conexao ao falar com o Telegram.")
        return False

    if resposta.status_code != 200:
        print(f"O telegram recusou a mensagem: {resposta.status_code}")
        return False

    return True


def enviar_vaga(vaga):
    #Verifica se o link é seguro ou não 
    if not link_e_seguro(vaga.get("link")):
        print("Vaga pulada: link fora da lista permitida.")
        return False

    #Monta a mensagem da vaga que vai ser enviado
    titulo = vaga.get("titulo") or "Sem Título"
    nivel = vaga.get("nivel") or "não informado"
    texto = f"{titulo}\nNível: {nivel}\n{vaga['link']}"

    #Envia a mensagem - VAGA
    return enviar_texto(texto)