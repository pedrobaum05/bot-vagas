import time

from banco import buscar_vagas_novas, marcar_como_enviada
from enviar import enviar_vaga

def enviar_novas():
    vagas = buscar_vagas_novas()
    enviadas = 0
    nao_enviadas = 0

    #Fica repetindo e trazendo as vagas para a fila
    for vaga in vagas:
        #So vai ser enviada a vaga se o envio da vaga deu certo - True
        if enviar_vaga(vaga):
            marcar_como_enviada(vaga["id"])
            enviadas += 1
        else:
            nao_enviadas += 1

        #Faça uma pausa para não encher o telegram de pedidos - Vagas sendo enviadas
        time.sleep(1)

    print (f"Na fila: {len(vagas)} | Enviadas: {enviadas} | Não enviadas: {nao_enviadas}")

if __name__=="__main__":
    enviar_novas()