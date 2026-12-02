from scraper import buscar_todas_as_vagas
from filtros import vaga_passa_no_filtro
from banco import criar_tabela, salvar_vaga

def coletar_vagas(max_paginas=3):
    criar_tabela()
    vagas = buscar_todas_as_vagas(max_paginas)

    novas = 0
    barradas = 0
    for vaga in vagas:
        if not vaga_passa_no_filtro(vaga):
            barradas += 1
            #Vai para outra vaga
            continue
        if salvar_vaga(vaga): #Caso for verdadeiro adiciona uma nova vaga
            novas += 1

    print(f"Buscadas: {len(vagas)} | Barradas: {barradas} | Novas salvas: {novas}") 

#Só vai funcionar quando eu mesmo rodar o arquivo
if __name__ == "__main__":
    coletar_vagas()