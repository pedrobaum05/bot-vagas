from types import SimpleNamespace

import enviar

def test_telegram_recusou_retorna_false(monkeypatch):
    monkeypatch.setattr(enviar, "TOKEN", "falso")
    monkeypatch.setattr(enviar, "CHAT_ID", "1")
    resposta_falsa = SimpleNamespace(status_code=429)
    monkeypatch.setattr(enviar.requests, "post", lambda *args, **kwargs: resposta_falsa)

    assert enviar.enviar_texto("oi") is False