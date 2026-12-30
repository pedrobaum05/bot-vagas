import banco

def test_titulo_identico_nao_e_salvo_duas_vezes(tmp_path, monkeypatch):
    # Usa outro banco temporário para não usar o banco principal
    monkeypatch.setattr(banco, "NOME_DO_BANCO", tmp_path / "teste.db")
    banco.criar_tabela()

    ficha = {"fonte": "teste", "id_externo": "1", "titulo": "Dev Python Júnior"}
    assert banco.salvar_vaga(ficha) is True

    ficha["id_externo"] =  "2"
    assert banco.salvar_vaga(ficha) is False