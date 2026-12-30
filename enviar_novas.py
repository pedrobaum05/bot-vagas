import time

from banco import buscar_vagas_novas, marcar_como_barrada, marcar_como_enviada
from enviar import enviar_vaga, link_e_seguro

def enviar_novas():
    vagas = buscar_vagas_novas()
    enviadas = 0
    barradas = 0
    falhas = 0

    for vaga in vagas:
        #Link ruim: marca como barrada e passa para a próxima
        if not link_e_seguro(vaga.get("link")):
            marcar_como_barrada(vaga["id"])
            barradas += 1
            continue

        if enviar_vaga(vaga):
            marcar_como_enviada(vaga["id"])
            enviadas += 1
        else:
            falhas += 1  # continua com 0, tenta de novo depois

        time.sleep(1)  # pausa para respeitar o Telegram

    print(f"Na fila: {len(vagas)} | Enviadas: {enviadas} | Barradas: {barradas} | Falhas: {falhas}")

if __name__ == "__main__":
    enviar_novas()