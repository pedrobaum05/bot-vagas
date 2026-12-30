from filtros import vaga_passa_no_filtro

def test_junior_full_stack_entra():
    ficha = {"titulo": "Desenvolvedor Full Stack júnior", "nivel": "junior"}
    assert vaga_passa_no_filtro(ficha) is True

def test_senior_fica_de_fora():
    ficha = {"titulo": "Desenvolvedor React Sênior", "nivel": "senior"}
    assert vaga_passa_no_filtro(ficha) is False

def test_abreviacao_pl_fica_de_fora():
    ficha = {"titulo": "Dev Python PL", "nivel": "desconhecido"}
    assert vaga_passa_no_filtro(ficha) is False

def test_vaga_de_outra_area_fica_de_fora():
    ficha = {"titulo": "Designer Gráfico", "nivel": "desconhecido"}
    assert vaga_passa_no_filtro(ficha) is False