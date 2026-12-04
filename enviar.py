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