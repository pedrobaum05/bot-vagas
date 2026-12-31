from extrair import extrair_empresa, extrair_local

def test_titulo_completo():
    titulo = "[Recife - Híbrido] AI Engineer Jr. na hsnlabs"
    assert extrair_local(titulo) == "Recife - Híbrido"
    assert extrair_empresa(titulo) == "hsnlabs"

def test_titulo_sem_padrao():
    assert extrair_local("Dev Python Júnior") is None
    assert extrair_empresa("Dev Python Júnior") is None